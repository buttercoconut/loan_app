# models/customer.py
from sqlalchemy import Column, Integer, String, Date, Float
from sqlalchemy.orm import relationship
from . import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone = Column(String(20), unique=True, index=True, nullable=False)
    date_of_birth = Column(Date, nullable=False)
    address = Column(String(255), nullable=False)
    income = Column(Float, nullable=False)

    # Relationships
    loan_applications = relationship("LoanApplication", back_populates="customer")
    credit_score = relationship("CreditScore", uselist=False, back_populates="customer")
    documents = relationship("Document", back_populates="customer")
