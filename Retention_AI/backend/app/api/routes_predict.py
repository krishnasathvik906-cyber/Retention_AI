from fastapi import APIRouter, HTTPException
from ..models.schemas import CustomerFeatures, ChurnPredictionResponse, ShapExplanationResponse
from ..services import ml_service

router = APIRouter(prefix="/api/predict", tags=["prediction"])


@router.post("/churn", response_model=ChurnPredictionResponse)
def predict_churn(customer: CustomerFeatures):
    try:
        result = ml_service.predict_churn(customer.model_dump())
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=f"Model artifacts not found: {e}")
    return ChurnPredictionResponse(customer_id=customer.customerID, **result)


@router.get("/shap/{customer_index}", response_model=ShapExplanationResponse)
def explain_customer(customer_index: int):
    try:
        drivers = ml_service.explain_prediction(customer_index)
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=f"Model artifacts not found: {e}")
    return ShapExplanationResponse(customer_id=str(customer_index), top_drivers=drivers)
