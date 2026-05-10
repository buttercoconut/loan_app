# models/credit_score.py
from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class CreditScore(Base):
    __tablename__ = "credit_scores"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), unique=True, nullable=False)
    score = Column(Integer, nullable=False)
    source = Column(String(50), nullable=False)
    retrieved_at = Column(Date, nullable=False)

    customer = relationship("Customer", back_populates="credit_score")
