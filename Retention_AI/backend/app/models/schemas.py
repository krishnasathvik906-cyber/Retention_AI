from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class CustomerFeatures(BaseModel):
    customerID: str
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


class ChurnPredictionResponse(BaseModel):
    customer_id: str
    churn_probability: float
    risk_tier: str
    hybrid_model_probability: float
    xgboost_probability: float


class ShapFeatureContribution(BaseModel):
    feature: str
    shap_value: float
    direction: str


class ShapExplanationResponse(BaseModel):
    customer_id: str
    top_drivers: List[ShapFeatureContribution]


class InterventionCreate(BaseModel):
    customer_id: str
    action_type: str = Field(..., examples=["discount_offer", "loyalty_call", "plan_upgrade", "retention_credit"])
    notes: Optional[str] = None
    cost: float = 0.0


class InterventionOut(InterventionCreate):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class WalletTransactionOut(BaseModel):
    id: int
    customer_id: str
    amount: float
    transaction_type: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class WalletBalanceResponse(BaseModel):
    customer_id: str
    balance: float
    transactions: List[WalletTransactionOut]
