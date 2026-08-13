from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(String, primary_key=True, index=True)  # customerID
    name = Column(String, nullable=True)
    contract = Column(String, nullable=True)
    monthly_charges = Column(Float, nullable=True)
    tenure = Column(Integer, nullable=True)
    churn_probability = Column(Float, nullable=True)
    risk_tier = Column(String, nullable=True, default="Unknown")
    last_scored_at = Column(DateTime(timezone=True), onupdate=func.now())


class Intervention(Base):
    __tablename__ = "interventions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(String, ForeignKey("customers.id"), index=True)
    action_type = Column(String, nullable=False)
    notes = Column(String, nullable=True)
    cost = Column(Float, default=0.0)
    status = Column(String, default="pending")  # pending | approved | executed | rejected
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class WalletTransaction(Base):
    __tablename__ = "wallet_transactions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(String, ForeignKey("customers.id"), index=True)
    amount = Column(Float, nullable=False)          # negative = spend, positive = credit
    transaction_type = Column(String, nullable=False)  # credit | debit
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
