# routes/loan_application.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import LoanApplication, LoanProduct, Customer, LoanStatus
from ..config import settings
from ..services.loan_application_service import process_loan_application
from datetime import date

router = APIRouter()

async def get_db() -> AsyncSession:
    from ..config import engine
    async_session = AsyncSession(bind=engine, expire_on_commit=False)
    try:
        yield async_session
    finally:
        await async_session.close()

@router.post("/apply", status_code=status.HTTP_202_ACCEPTED)
async def apply_loan(application: LoanApplication, db: AsyncSession = Depends(get_db)):
    # Basic validation
    product = await db.get(LoanProduct, application.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Loan product not found")
    if application.amount > product.max_amount:
        raise HTTPException(status_code=400, detail="Amount exceeds product limit")
    if application.term_months > product.max_term_months:
        raise HTTPException(status_code=400, detail="Term exceeds product limit")

    application.status = LoanStatus.PENDING
    application.applied_at = date.today()
    db.add(application)
    await db.commit()
    await db.refresh(application)

    # Trigger async review
    await process_loan_application(application.id)
    return {"message": "Loan application submitted", "application_id": application.id}

@router.get("/{application_id}")
async def get_application(application_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(LoanApplication).where(LoanApplication.id == application_id))
    application = result.scalar_one_or_none()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application
