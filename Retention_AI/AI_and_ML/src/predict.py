"""Single-customer inference using the Hybrid + XGBoost ensemble.
Also the module the FastAPI backend imports for live scoring."""
import json
import argparse
import numpy as np
import torch
import joblib

from . import config
from .preprocessing import CATEGORICAL_COLS, NUMERIC_COLS, get_feature_columns
from .models.hybrid import CNNLSTMHybrid
from .models.xgb_model import load_xgb


class ChurnPredictor:
    """Loads all artifacts once; call .predict(dict) for a single customer."""

    def __init__(self):
        self.encoders = joblib.load(config.ARTIFACT_DIR / "encoders.joblib")
        self.scaler = joblib.load(config.ARTIFACT_DIR / "scaler.joblib")
        self.feature_cols = joblib.load(config.ARTIFACT_DIR / "feature_cols.joblib")
        num_features = joblib.load(config.ARTIFACT_DIR / "num_features.joblib")

        self.hybrid = CNNLSTMHybrid(num_features).to(config.DEVICE)
        self.hybrid.load_state_dict(
            torch.load(config.ARTIFACT_DIR / "hybrid_model.pt", map_location=config.DEVICE)
        )
        self.hybrid.eval()

        self.xgb = load_xgb()

    def _prepare(self, raw: dict) -> np.ndarray:
        import pandas as pd
        df = pd.DataFrame([raw])
        df["TotalCharges"] = pd.to_numeric(df.get("TotalCharges", 0), errors="coerce").fillna(0)
        df["avg_monthly_spend"] = df["TotalCharges"] / df["tenure"].replace(0, 1)
        df["charge_per_tenure_ratio"] = df["MonthlyCharges"] / (df["tenure"] + 1)
        df["is_new_customer"] = (df["tenure"] <= 3).astype(int)
        df["is_long_term_customer"] = (df["tenure"] >= 48).astype(int)
        df["SeniorCitizen"] = df["SeniorCitizen"].astype(str)

        for col in CATEGORICAL_COLS:
            le = self.encoders[col]
            val = str(df.at[0, col])
            df.at[0, col] = val if val in le.classes_ else le.classes_[0]
            df[col] = le.transform(df[col].astype(str))

        engineered_cols = [
            "avg_monthly_spend", "charge_per_tenure_ratio",
            "is_new_customer", "is_long_term_customer",
        ]
        scale_cols = NUMERIC_COLS + engineered_cols
        df[scale_cols] = self.scaler.transform(df[scale_cols])

        X = df[self.feature_cols].values.astype(np.float32)
        return X

    def predict(self, raw_customer: dict) -> dict:
        X = self._prepare(raw_customer)

        with torch.no_grad():
            x_tensor = torch.tensor(X, dtype=torch.float32).unsqueeze(1).to(config.DEVICE)
            hybrid_prob = torch.sigmoid(self.hybrid(x_tensor)).cpu().numpy()[0]

        xgb_prob = self.xgb.predict_proba(X)[:, 1][0]
        ensemble_prob = float(config.W_DEEP * hybrid_prob + (1 - config.W_DEEP) * xgb_prob)

        risk_tier = "High" if ensemble_prob >= 0.6 else "Medium" if ensemble_prob >= 0.3 else "Low"

        return {
            "churn_probability": round(ensemble_prob, 4),
            "risk_tier": risk_tier,
            "hybrid_model_probability": round(float(hybrid_prob), 4),
            "xgboost_probability": round(float(xgb_prob), 4),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to a JSON file with one customer's raw features")
    args = parser.parse_args()

    with open(args.input) as f:
        customer = json.load(f)

    predictor = ChurnPredictor()
    result = predictor.predict(customer)
    print(json.dumps(result, indent=2))
