# models/loan_product.py
from sqlalchemy import Column, Integer, String, Float, Boolean
from . import Base

class LoanProduct(Base):
    __tablename__ = "loan_products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(255))
    interest_rate = Column(Float, nullable=False)
    max_amount = Column(Float, nullable=False)
    min_credit_score = Column(Integer, nullable=False)
    max_term_months = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)
