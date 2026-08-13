# AI and ML — Churn Intelligence Core

Deep learning + gradient boosting ensemble for customer churn prediction,
trained on the **IBM Telco Customer Churn** dataset, with SHAP-based
explainability so every prediction can be justified to a retention manager.

## Models
| Model | Role |
|---|---|
| 1D-CNN | Learns local feature-interaction patterns across engineered numeric/categorical embeddings |
| LSTM | Captures sequential/temporal billing & usage behavior (tenure trajectory) |
| CNN-LSTM Hybrid | CNN feature extractor feeding an LSTM head, trained end-to-end with **AdamW** |
| XGBoost | Strong tabular baseline, also used as the primary SHAP explainer (TreeExplainer) |

Final churn probability = weighted ensemble of the Hybrid deep model and XGBoost.

## Setup
```bash
pip install -r requirements.txt
```

Place the IBM Telco Customer Churn CSV (`WA_Fn-UseC_-Telco-Customer-Churn.csv`,
downloadable from Kaggle / IBM Sample Data Sets) at:
```
AI_and_ML/data/telco_churn.csv
```

## Usage
```bash
python -m src.train            # trains CNN, LSTM, Hybrid (AdamW) + XGBoost, saves artifacts to /artifacts
python -m src.evaluate         # prints metrics for all models on held-out test set
python -m src.explain          # generates SHAP summary + per-customer force plots
python -m src.predict --input sample_customer.json   # single-customer inference
```

## Directory
```
AI_and_ML/
├── data/                  # place IBM Telco CSV here
├── artifacts/             # saved models, scalers, encoders (created at train time)
├── notebooks/             # exploratory analysis
└── src/
    ├── config.py
    ├── preprocessing.py
    ├── dataset.py
    ├── models/
    │   ├── cnn1d.py
    │   ├── lstm.py
    │   ├── hybrid.py
    │   └── xgb_model.py
    ├── train.py
    ├── evaluate.py
    ├── explain.py          # SHAP
    └── predict.py
```
