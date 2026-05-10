# routes/customer.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import Customer, LoanApplication
from ..config import settings
from ..services.credit_score_service import get_credit_score
from datetime import date

router = APIRouter()

# Dependency to get DB session
async def get_db() -> AsyncSession:
    from ..config import engine
    async_session = AsyncSession(bind=engine, expire_on_commit=False)
    try:
        yield async_session
    finally:
        await async_session.close()

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_customer(customer: Customer, db: AsyncSession = Depends(get_db)):
    db.add(customer)
    await db.commit()
    await db.refresh(customer)
    # Trigger credit score fetch asynchronously
    await get_credit_score(customer.id)
    return customer

@router.get("/{customer_id}")
async def get_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Customer).where(Customer.id == customer_id))
    customer = result.scalar_one_or_none()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.get("/{customer_id}/loans")
async def list_loans(customer_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(LoanApplication).where(LoanApplication.customer_id == customer_id))
    loans = result.scalars().all()
    return loans
