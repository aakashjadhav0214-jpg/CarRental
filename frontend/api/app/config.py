from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Vehicle Rental API"
    DATABASE_URL: str = os.getenv("DATABASE_URL") or ("sqlite:////tmp/rental.db" if os.getenv("VERCEL") else "sqlite:///./rental.db")
    
    JWT_SECRET: str = "your_super_secret_jwt_key_here_please_change_in_production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 # 7 days
    
    RAZORPAY_KEY_ID: str = ""
    RAZORPAY_KEY_SECRET: str = ""

    # Initial Admin credentials
    ADMIN_EMAIL: str = "admin@skr.com"
    ADMIN_PASSWORD: str = "ShriKrishna@2026!"

    class Config:
        env_file = ".env"

settings = Settings()

# Pin the Postgres driver to psycopg2 (the one in requirements.txt). SQLAlchemy 2.1+
# maps a bare postgresql:// URL to psycopg v3, which is not installed and crashes startup.
for _prefix in ("postgres://", "postgresql://"):
    if settings.DATABASE_URL and settings.DATABASE_URL.startswith(_prefix):
        settings.DATABASE_URL = "postgresql+psycopg2://" + settings.DATABASE_URL[len(_prefix):]
        break
