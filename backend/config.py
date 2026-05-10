# config.py
import os
from pydantic import BaseSettings
from sqlalchemy.ext.asyncio import create_async_engine

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/loan_db")
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    # RabbitMQ
    RABBITMQ_URL: str = os.getenv("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/")
    # External Credit API
    CREDIT_API_URL: str = os.getenv("CREDIT_API_URL", "https://api.creditprovider.com/v1/score")
    CREDIT_API_KEY: str = os.getenv("CREDIT_API_KEY", "dummy_key")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
# Async SQLAlchemy engine
engine = create_async_engine(settings.DATABASE_URL, echo=False)
