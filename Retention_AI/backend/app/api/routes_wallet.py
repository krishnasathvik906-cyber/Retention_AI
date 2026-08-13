from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..db import models
from ..models.schemas import WalletBalanceResponse

router = APIRouter(prefix="/api/wallet", tags=["wallet"])


@router.get("/{customer_id}", response_model=WalletBalanceResponse)
def get_wallet(customer_id: str, db: Session = Depends(get_db)):
    transactions = (
        db.query(models.WalletTransaction)
        .filter(models.WalletTransaction.customer_id == customer_id)
        .order_by(models.WalletTransaction.created_at.desc())
        .all()
    )
    balance = sum(t.amount for t in transactions)
    return WalletBalanceResponse(customer_id=customer_id, balance=balance, transactions=transactions)


@router.post("/{customer_id}/spend", response_model=WalletBalanceResponse)
def spend_wallet(customer_id: str, amount: float, description: str = "", db: Session = Depends(get_db)):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Spend amount must be positive")
    tx = models.WalletTransaction(
        customer_id=customer_id, amount=-amount,
        transaction_type="debit", description=description,
    )
    db.add(tx)
    db.commit()
    return get_wallet(customer_id, db)


@router.post("/{customer_id}/credit", response_model=WalletBalanceResponse)
def credit_wallet(customer_id: str, amount: float, description: str = "", db: Session = Depends(get_db)):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Credit amount must be positive")
    tx = models.WalletTransaction(
        customer_id=customer_id, amount=amount,
        transaction_type="credit", description=description,
    )
    db.add(tx)
    db.commit()
    return get_wallet(customer_id, db)
