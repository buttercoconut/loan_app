# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import customer, loan_application
from .config import settings
from .models import Base, engine
import asyncio

app = FastAPI(title="Loan Application API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(customer.router, prefix="/customers", tags=["customers"])
app.include_router(loan_application.router, prefix="/loans", tags=["loans"])

# Startup event: create tables
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Health check
@app.get("/health")
async def health():
    return {"status": "ok"}
