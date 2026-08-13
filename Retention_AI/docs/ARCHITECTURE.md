# Architecture — Intervention Wallet

```
                     ┌─────────────────────────┐
                     │        Frontend         │
                     │  HTML / CSS / vanilla JS │
                     │  (Wallet UI, Ledger,     │
                     │   SHAP explainability)   │
                     └────────────┬─────────────┘
                                  │ REST (fetch)
                                  ▼
                     ┌─────────────────────────┐
                     │         Backend          │
                     │        FastAPI            │
                     │  /api/predict/*            │
                     │  /api/customers             │
                     │  /api/interventions          │
                     │  /api/wallet/*                 │
                     └───────┬───────────┬─────────┘
                             │           │
                 imports     │           │  SQLAlchemy ORM
                             ▼           ▼
              ┌───────────────────┐   ┌─────────────┐
              │     AI and ML      │   │  Database    │
              │  CNN-LSTM Hybrid   │   │  (Postgres/  │
              │  (AdamW) + XGBoost │   │   SQLite)    │
              │  + SHAP explainer  │   │              │
              └────────┬───────────┘   └─────────────┘
                       │
                       ▼
          IBM Telco Customer Churn dataset
```

## Data flow
1. `AI_and_ML/src/train.py` trains the CNN-LSTM hybrid (AdamW) and XGBoost
   on the IBM Telco Customer Churn dataset, saving artifacts to `artifacts/`.
2. `backend/app/services/ml_service.py` lazily loads those artifacts and
   exposes them through `/api/predict/churn` and `/api/predict/shap/{i}`.
3. The frontend calls the backend for live scores; if the backend is
   unreachable it falls back to realistic demo data so the UI still renders.
4. Retention managers spend a **wallet** balance against high-risk customers
   by creating `interventions`, which post `wallet_transactions` (debits) —
   this is the "intervention wallet" concept end to end.

## Robustness choices
- **Model-agnostic ensemble**: hybrid deep model + XGBoost are combined by a
  configurable weight (`W_DEEP`), so either can be swapped or reweighted.
- **Graceful degradation**: frontend never hard-fails if the backend or model
  artifacts are missing.
- **Explainability by default**: every churn score has a SHAP-backed
  explanation surfaced directly in the UI, not just a number.
- **Separation of concerns**: ML, API, DB, and UI are independent folders
  with their own dependency files, so any layer can be redeployed alone.
