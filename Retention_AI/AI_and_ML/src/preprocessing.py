"""
Loads and cleans the IBM Telco Customer Churn dataset, engineers features,
and returns train/val/test splits ready for both the deep models and XGBoost.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib

from . import config


NUMERIC_COLS = ["tenure", "MonthlyCharges", "TotalCharges"]

CATEGORICAL_COLS = [
    "gender", "SeniorCitizen", "Partner", "Dependents", "PhoneService",
    "MultipleLines", "InternetService", "OnlineSecurity", "OnlineBackup",
    "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies",
    "Contract", "PaperlessBilling", "PaymentMethod",
]


def load_raw(path=None) -> pd.DataFrame:
    path = path or config.RAW_CSV_PATH
    if not path.exists():
        raise FileNotFoundError(
            f"IBM Telco churn CSV not found at {path}. "
            "Download 'WA_Fn-UseC_-Telco-Customer-Churn.csv' and place it there."
        )
    df = pd.read_csv(path)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # TotalCharges is object with some blank strings in the raw IBM dataset
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())
    df[config.TARGET_COL] = df[config.TARGET_COL].map({"Yes": 1, "No": 0})
    df["SeniorCitizen"] = df["SeniorCitizen"].astype(str)
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["avg_monthly_spend"] = df["TotalCharges"] / df["tenure"].replace(0, 1)
    df["charge_per_tenure_ratio"] = df["MonthlyCharges"] / (df["tenure"] + 1)
    df["is_new_customer"] = (df["tenure"] <= 3).astype(int)
    df["is_long_term_customer"] = (df["tenure"] >= 48).astype(int)
    return df


def encode_and_scale(df: pd.DataFrame, fit=True, encoders=None, scaler=None):
    df = df.copy()
    encoders = encoders or {}

    for col in CATEGORICAL_COLS:
        if fit:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str))
            encoders[col] = le
        else:
            le = encoders[col]
            df[col] = df[col].astype(str).map(
                lambda v: v if v in le.classes_ else le.classes_[0]
            )
            df[col] = le.transform(df[col])

    engineered_cols = [
        "avg_monthly_spend", "charge_per_tenure_ratio",
        "is_new_customer", "is_long_term_customer",
    ]
    scale_cols = NUMERIC_COLS + engineered_cols

    if fit:
        scaler = StandardScaler()
        df[scale_cols] = scaler.fit_transform(df[scale_cols])
    else:
        df[scale_cols] = scaler.transform(df[scale_cols])

    return df, encoders, scaler


def get_feature_columns():
    engineered_cols = [
        "avg_monthly_spend", "charge_per_tenure_ratio",
        "is_new_customer", "is_long_term_customer",
    ]
    return NUMERIC_COLS + CATEGORICAL_COLS + engineered_cols


def build_dataset():
    """
    Full pipeline: load -> clean -> engineer -> encode/scale -> split.
    Saves the fitted encoders/scaler to artifacts/ for reuse at inference time.
    """
    df = load_raw()
    df = clean(df)
    df = engineer_features(df)

    feature_cols = get_feature_columns()
    X_raw = df[feature_cols]
    y = df[config.TARGET_COL].values
    ids = df[config.ID_COL].values

    X_train_raw, X_temp_raw, y_train, y_temp, id_train, id_temp = train_test_split(
        X_raw, y, ids, test_size=config.TEST_SIZE + config.VAL_SIZE,
        stratify=y, random_state=config.RANDOM_STATE,
    )
    rel_val = config.VAL_SIZE / (config.TEST_SIZE + config.VAL_SIZE)
    X_val_raw, X_test_raw, y_val, y_test, id_val, id_test = train_test_split(
        X_temp_raw, y_temp, id_temp, test_size=1 - rel_val,
        stratify=y_temp, random_state=config.RANDOM_STATE,
    )

    X_train, encoders, scaler = encode_and_scale(X_train_raw, fit=True)
    X_val, _, _ = encode_and_scale(X_val_raw, fit=False, encoders=encoders, scaler=scaler)
    X_test, _, _ = encode_and_scale(X_test_raw, fit=False, encoders=encoders, scaler=scaler)

    joblib.dump(encoders, config.ARTIFACT_DIR / "encoders.joblib")
    joblib.dump(scaler, config.ARTIFACT_DIR / "scaler.joblib")
    joblib.dump(feature_cols, config.ARTIFACT_DIR / "feature_cols.joblib")

    return {
        "X_train": X_train.values.astype(np.float32), "y_train": y_train,
        "X_val": X_val.values.astype(np.float32), "y_val": y_val,
        "X_test": X_test.values.astype(np.float32), "y_test": y_test,
        "id_test": id_test,
        "feature_cols": feature_cols,
    }


if __name__ == "__main__":
    data = build_dataset()
    print(f"Train: {data['X_train'].shape}  Val: {data['X_val'].shape}  Test: {data['X_test'].shape}")
    print(f"Churn rate (train): {data['y_train'].mean():.2%}")
