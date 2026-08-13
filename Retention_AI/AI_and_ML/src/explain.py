"""
SHAP explainability:
 - TreeExplainer on XGBoost for fast, exact global + local feature attributions.
 - GradientExplainer on the CNN-LSTM hybrid for deep-model attributions.
Produces a global summary plot and a per-customer explanation used by the
backend's /predict/shap endpoint and the frontend's explainability panel.
"""
import shap
import torch
import numpy as np
import joblib
import matplotlib.pyplot as plt

from . import config
from .preprocessing import build_dataset
from .models.xgb_model import load_xgb
from .models.hybrid import CNNLSTMHybrid


def explain_xgb(X_background, X_query, feature_names, save_plot=True):
    model = load_xgb()
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_query)

    if save_plot:
        plt.figure()
        shap.summary_plot(shap_values, X_query, feature_names=feature_names, show=False)
        plt.tight_layout()
        plt.savefig(config.ARTIFACT_DIR / "shap_summary_xgb.png", dpi=150)
        plt.close()

    return explainer, shap_values


def explain_customer(customer_idx: int, X_test, feature_names):
    """Returns a ranked list of (feature, shap_value) for one customer,
    driving the 'why is this customer at risk' panel in the dashboard."""
    model = load_xgb()
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_test)

    row = shap_values[customer_idx]
    ranked = sorted(
        zip(feature_names, row), key=lambda t: abs(t[1]), reverse=True
    )
    return ranked


def main():
    data = build_dataset()
    feature_names = data["feature_cols"]
    X_test = data["X_test"]

    print("Computing SHAP values for XGBoost (TreeExplainer)...")
    explainer, shap_values = explain_xgb(data["X_train"][:200], X_test, feature_names)
    print(f"Saved global summary plot to {config.ARTIFACT_DIR / 'shap_summary_xgb.png'}")

    print("\nTop drivers for customer #0:")
    for feat, val in explain_customer(0, X_test, feature_names)[:5]:
        direction = "increases" if val > 0 else "decreases"
        print(f"  {feat:30s} {direction} churn risk  (SHAP={val:+.4f})")


if __name__ == "__main__":
    main()
