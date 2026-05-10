# services/credit_score_service.py
import httpx
from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession
from ..config import settings
from ..models import CreditScore, Customer

async def get_credit_score(customer_id: int) -> CreditScore:
    """Fetch credit score from external API and store in DB."""
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            settings.CREDIT_API_URL,
            params={"customer_id": customer_id},
            headers={"Authorization": f"Bearer {settings.CREDIT_API_KEY}"},
        )
        resp.raise_for_status()
        data = resp.json()
        score = data.get("score")
        source = data.get("source", "external_api")

    async with AsyncSession(bind=client) as db:
        credit = CreditScore(
            customer_id=customer_id,
            score=score,
            source=source,
            retrieved_at=date.today(),
        )
        db.add(credit)
        await db.commit()
        await db.refresh(credit)
    return credit
