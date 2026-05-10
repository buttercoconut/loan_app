# models/document.py
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    type = Column(String(50), nullable=False)
    url = Column(String(255), nullable=False)
    uploaded_at = Column(Date, nullable=False)

    customer = relationship("Customer", back_populates="documents")
