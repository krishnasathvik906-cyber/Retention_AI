"""
Central configuration for the AI_and_ML churn intelligence pipeline.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
ARTIFACT_DIR = BASE_DIR / "artifacts"
ARTIFACT_DIR.mkdir(exist_ok=True)

RAW_CSV_PATH = DATA_DIR / "telco_churn.csv"

TARGET_COL = "Churn"
ID_COL = "customerID"

# Train/val/test split
TEST_SIZE = 0.15
VAL_SIZE = 0.15
RANDOM_STATE = 42

# Deep model hyperparameters
DEVICE = "cuda" if __import__("torch").cuda.is_available() else "cpu"
BATCH_SIZE = 64
EPOCHS = 60
LEARNING_RATE = 1e-3
WEIGHT_DECAY = 1e-4          # AdamW L2 regularization
EARLY_STOP_PATIENCE = 8
DROPOUT = 0.3

# CNN
CNN_CHANNELS = [32, 64]
CNN_KERNEL_SIZE = 3

# LSTM
LSTM_HIDDEN_SIZE = 64
LSTM_NUM_LAYERS = 2

# XGBoost
XGB_PARAMS = dict(
    n_estimators=400,
    max_depth=5,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    eval_metric="auc",
    objective="binary:logistic",
    random_state=RANDOM_STATE,
)

# Ensemble weighting: final_prob = W_DEEP * hybrid_prob + (1 - W_DEEP) * xgb_prob
W_DEEP = 0.45
