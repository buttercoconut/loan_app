# models/__init__.py
from .customer import Customer
from .loan_application import LoanApplication
from .loan_product import LoanProduct
from .credit_score import CreditScore
from .document import Document

# SQLAlchemy base
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
