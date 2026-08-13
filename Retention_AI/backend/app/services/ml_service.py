"""
Thin wrapper around AI_and_ML.src.predict.ChurnPredictor and
AI_and_ML.src.explain so the API layer stays framework-agnostic.
Lazily loads models once (they're heavy) and reuses across requests.
"""
import sys
from pathlib import Path
from functools import lru_cache

# Make the AI_and_ML package importable from the backend
AI_ML_ROOT = Path(__file__).resolve().parents[2] / "AI_and_ML"
sys.path.insert(0, str(AI_ML_ROOT.parent))

from AI_and_ML.src.predict import ChurnPredictor          # noqa: E402
from AI_and_ML.src.explain import explain_customer         # noqa: E402
from AI_and_ML.src.preprocessing import build_dataset       # noqa: E402


@lru_cache(maxsize=1)
def get_predictor() -> ChurnPredictor:
    return ChurnPredictor()


def predict_churn(customer_raw: dict) -> dict:
    predictor = get_predictor()
    return predictor.predict(customer_raw)


def explain_prediction(customer_index: int) -> list[dict]:
    """Returns SHAP-ranked feature contributions for a customer already
    present in the held-out test split (demo/dev convenience path)."""
    data = build_dataset()
    ranked = explain_customer(customer_index, data["X_test"], data["feature_cols"])
    return [
        {
            "feature": feat,
            "shap_value": round(float(val), 4),
            "direction": "increases_risk" if val > 0 else "decreases_risk",
        }
        for feat, val in ranked
    ]
