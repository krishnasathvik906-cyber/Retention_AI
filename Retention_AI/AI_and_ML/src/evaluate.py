"""Evaluates the Hybrid deep model, XGBoost, and the ensemble on the test set."""
import torch
import joblib
import numpy as np
from sklearn.metrics import roc_auc_score, f1_score, accuracy_score, precision_score, recall_score

from . import config
from .preprocessing import build_dataset
from .models.hybrid import CNNLSTMHybrid
from .models.xgb_model import load_xgb


def load_hybrid(num_features):
    model = CNNLSTMHybrid(num_features).to(config.DEVICE)
    model.load_state_dict(torch.load(config.ARTIFACT_DIR / "hybrid_model.pt", map_location=config.DEVICE))
    model.eval()
    return model


def report(name, y_true, y_prob, threshold=0.5):
    y_pred = (y_prob >= threshold).astype(int)
    print(f"\n--- {name} ---")
    print(f"AUC:       {roc_auc_score(y_true, y_prob):.4f}")
    print(f"Accuracy:  {accuracy_score(y_true, y_pred):.4f}")
    print(f"Precision: {precision_score(y_true, y_pred):.4f}")
    print(f"Recall:    {recall_score(y_true, y_pred):.4f}")
    print(f"F1:        {f1_score(y_true, y_pred):.4f}")


def main():
    data = build_dataset()
    X_test, y_test = data["X_test"], data["y_test"]
    num_features = X_test.shape[1]

    hybrid = load_hybrid(num_features)
    with torch.no_grad():
        x_tensor = torch.tensor(X_test, dtype=torch.float32).unsqueeze(1).to(config.DEVICE)
        hybrid_prob = torch.sigmoid(hybrid(x_tensor)).cpu().numpy()

    xgb_model = load_xgb()
    xgb_prob = xgb_model.predict_proba(X_test)[:, 1]

    ensemble_prob = config.W_DEEP * hybrid_prob + (1 - config.W_DEEP) * xgb_prob

    report("CNN-LSTM Hybrid (AdamW)", y_test, hybrid_prob)
    report("XGBoost", y_test, xgb_prob)
    report("Ensemble", y_test, ensemble_prob)


if __name__ == "__main__":
    main()
