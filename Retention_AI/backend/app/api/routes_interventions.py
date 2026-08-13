from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..db import models
from ..models.schemas import InterventionCreate, InterventionOut

router = APIRouter(prefix="/api/interventions", tags=["interventions"])


@router.get("", response_model=list[InterventionOut])
def list_interventions(db: Session = Depends(get_db)):
    return db.query(models.Intervention).all()


@router.post("", response_model=InterventionOut, status_code=201)
def create_intervention(payload: InterventionCreate, db: Session = Depends(get_db)):
    intervention = models.Intervention(**payload.model_dump(), status="pending")
    db.add(intervention)
    db.commit()
    db.refresh(intervention)
    return intervention


@router.post("/{intervention_id}/approve", response_model=InterventionOut)
def approve_intervention(intervention_id: int, db: Session = Depends(get_db)):
    intervention = db.query(models.Intervention).get(intervention_id)
    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention not found")
    intervention.status = "approved"
    db.commit()
    db.refresh(intervention)
    return intervention
