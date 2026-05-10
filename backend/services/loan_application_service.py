# services/loan_application_service.py
import asyncio
from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession
from ..config import settings
from ..models import LoanApplication, LoanStatus, Customer, CreditScore

async def process_loan_application(application_id: int):
    """Background task to review and approve/reject loan."""
    async with AsyncSession(bind=settings.engine) as db:
        app = await db.get(LoanApplication, application_id)
        if not app:
            return
        # Fetch customer and credit score
        customer = await db.get(Customer, app.customer_id)
        credit = await db.get(CreditScore, customer.id)
        # Simple rule‑based decision
        if credit and credit.score >= 700:
            app.status = LoanStatus.APPROVED
            app.approved_at = date.today()
        else:
            app.status = LoanStatus.REJECTED
            app.rejected_at = date.today()
        await db.commit()
        await db.refresh(app)
    # Notify via RabbitMQ (pseudo‑code)
    await notify_customer(app)

async def notify_customer(application: LoanApplication):
    # Placeholder for RabbitMQ publish logic
    pass
