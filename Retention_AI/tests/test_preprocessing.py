"""Tests for AI_and_ML.src.preprocessing — run with: pytest tests/"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from AI_and_ML.src import preprocessing as pp


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "customerID": ["A1", "A2"],
        "gender": ["Male", "Female"],
        "SeniorCitizen": [0, 1],
        "Partner": ["Yes", "No"],
        "Dependents": ["No", "No"],
        "tenure": [5, 0],
        "PhoneService": ["Yes", "Yes"],
        "MultipleLines": ["No", "No"],
        "InternetService": ["Fiber optic", "DSL"],
        "OnlineSecurity": ["No", "Yes"],
        "OnlineBackup": ["Yes", "No"],
        "DeviceProtection": ["No", "No"],
        "TechSupport": ["No", "Yes"],
        "StreamingTV": ["Yes", "No"],
        "StreamingMovies": ["Yes", "No"],
        "Contract": ["Month-to-month", "Two year"],
        "PaperlessBilling": ["Yes", "No"],
        "PaymentMethod": ["Electronic check", "Mailed check"],
        "MonthlyCharges": [85.5, 20.0],
        "TotalCharges": ["427.5", " "],
        "Churn": ["Yes", "No"],
    })


def test_clean_handles_blank_total_charges(sample_df):
    cleaned = pp.clean(sample_df)
    assert cleaned["TotalCharges"].isna().sum() == 0
    assert cleaned["Churn"].tolist() == [1, 0]


def test_engineer_features_adds_columns(sample_df):
    cleaned = pp.clean(sample_df)
    engineered = pp.engineer_features(cleaned)
    for col in ["avg_monthly_spend", "charge_per_tenure_ratio", "is_new_customer", "is_long_term_customer"]:
        assert col in engineered.columns
    assert engineered.loc[0, "is_new_customer"] == 0  # tenure=5 > 3
    assert engineered.loc[1, "is_new_customer"] == 1  # tenure=0 <= 3
