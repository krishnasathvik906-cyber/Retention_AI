"""XGBoost churn classifier — the primary SHAP TreeExplainer target."""
import xgboost as xgb
import joblib
from .. import config


def build_xgb_model():
    return xgb.XGBClassifier(**config.XGB_PARAMS)


def train_xgb(X_train, y_train, X_val, y_val):
    model = build_xgb_model()
    model.fit(
        X_train, y_train,
        eval_set=[(X_val, y_val)],
        verbose=False,
    )
    return model


def save_xgb(model, path=None):
    path = path or (config.ARTIFACT_DIR / "xgb_model.joblib")
    joblib.dump(model, path)


def load_xgb(path=None):
    path = path or (config.ARTIFACT_DIR / "xgb_model.joblib")
    return joblib.load(path)
