# API Reference — Intervention Wallet Backend

Base URL: `http://localhost:8000`

## Health
`GET /health` → `{ "status": "ok", "app": "...", "env": "..." }`

## Prediction
`POST /api/predict/churn`
Body: `CustomerFeatures` (see `backend/app/models/schemas.py`)
Response:
```json
{
  "customer_id": "7590-VHVEG",
  "churn_probability": 0.82,
  "risk_tier": "High",
  "hybrid_model_probability": 0.79,
  "xgboost_probability": 0.85
}
```

`GET /api/predict/shap/{customer_index}` → ranked SHAP feature contributions
for a customer in the held-out test split.

## Customers
`GET /api/customers` — list scored customers
`GET /api/customers/{id}` — single customer

## Interventions
`GET /api/interventions`
`POST /api/interventions` — create/schedule an action
`POST /api/interventions/{id}/approve`

## Wallet
`GET /api/wallet/{customer_id}` — balance + transaction history
`POST /api/wallet/{customer_id}/spend?amount=500&description=...`
`POST /api/wallet/{customer_id}/credit?amount=200&description=...`
