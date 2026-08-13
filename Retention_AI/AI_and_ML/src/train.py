"""
Trains the CNN-LSTM hybrid deep model (AdamW optimizer, early stopping)
and the XGBoost model, then saves all artifacts for the backend to load.
"""
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
import numpy as np
import joblib

from . import config
from .preprocessing import build_dataset
from .dataset import ChurnDataset
from .models.hybrid import CNNLSTMHybrid
from .models.xgb_model import train_xgb, save_xgb


def train_hybrid(data):
    train_ds = ChurnDataset(data["X_train"], data["y_train"])
    val_ds = ChurnDataset(data["X_val"], data["y_val"])
    train_loader = DataLoader(train_ds, batch_size=config.BATCH_SIZE, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=config.BATCH_SIZE)

    num_features = data["X_train"].shape[1]
    model = CNNLSTMHybrid(num_features).to(config.DEVICE)

    # AdamW: decoupled weight decay for better generalization on tabular data
    optimizer = torch.optim.AdamW(
        model.parameters(), lr=config.LEARNING_RATE, weight_decay=config.WEIGHT_DECAY
    )
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", factor=0.5, patience=3
    )

    pos_weight = torch.tensor(
        [(data["y_train"] == 0).sum() / max((data["y_train"] == 1).sum(), 1)],
        dtype=torch.float32,
    ).to(config.DEVICE)
    criterion = nn.BCEWithLogitsLoss(pos_weight=pos_weight)

    best_val_loss = float("inf")
    patience_counter = 0
    best_state = None

    for epoch in range(1, config.EPOCHS + 1):
        model.train()
        train_loss = 0.0
        for xb, yb in train_loader:
            xb, yb = xb.to(config.DEVICE), yb.to(config.DEVICE)
            optimizer.zero_grad()
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=5.0)
            optimizer.step()
            train_loss += loss.item() * xb.size(0)
        train_loss /= len(train_ds)

        model.eval()
        val_loss = 0.0
        with torch.no_grad():
            for xb, yb in val_loader:
                xb, yb = xb.to(config.DEVICE), yb.to(config.DEVICE)
                logits = model(xb)
                loss = criterion(logits, yb)
                val_loss += loss.item() * xb.size(0)
        val_loss /= len(val_ds)
        scheduler.step(val_loss)

        print(f"Epoch {epoch:03d} | train_loss={train_loss:.4f} | val_loss={val_loss:.4f}")

        if val_loss < best_val_loss:
            best_val_loss = val_loss
            best_state = {k: v.cpu().clone() for k, v in model.state_dict().items()}
            patience_counter = 0
        else:
            patience_counter += 1
            if patience_counter >= config.EARLY_STOP_PATIENCE:
                print(f"Early stopping at epoch {epoch} (best val_loss={best_val_loss:.4f})")
                break

    model.load_state_dict(best_state)
    torch.save(model.state_dict(), config.ARTIFACT_DIR / "hybrid_model.pt")
    joblib.dump(num_features, config.ARTIFACT_DIR / "num_features.joblib")
    return model


def main():
    print("Building dataset from IBM Telco Customer Churn CSV...")
    data = build_dataset()

    print("\n=== Training CNN-LSTM Hybrid (AdamW) ===")
    hybrid_model = train_hybrid(data)

    print("\n=== Training XGBoost ===")
    xgb_model = train_xgb(data["X_train"], data["y_train"], data["X_val"], data["y_val"])
    save_xgb(xgb_model)

    print(f"\nAll artifacts saved to: {config.ARTIFACT_DIR}")


if __name__ == "__main__":
    main()
