# Backend — Intervention Wallet API

FastAPI service that serves churn predictions (from `AI_and_ML`), manages
customer & intervention records, and tracks the "wallet" of retention
credits/actions spent per customer.

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## Key endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/health` | Liveness check |
| GET | `/api/customers` | List customers with churn scores |
| GET | `/api/customers/{id}` | Single customer detail |
| POST | `/api/predict/churn` | Score a customer (Hybrid + XGBoost ensemble) |
| POST | `/api/predict/shap` | Per-customer SHAP explanation |
| GET | `/api/interventions` | List retention interventions |
| POST | `/api/interventions` | Create/schedule an intervention |
| GET | `/api/wallet/{customer_id}` | Wallet balance & transaction history |
| POST | `/api/wallet/{customer_id}/spend` | Debit wallet for an executed intervention |
