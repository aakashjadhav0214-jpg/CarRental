from pydantic_settings import BaseSettings
from typing import Optional
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DB_FILE = os.path.join(BASE_DIR, "rental.db")

class Settings(BaseSettings):
    PROJECT_NAME: str = "Vehicle Rental API"
    DATABASE_URL: str = os.getenv("DATABASE_URL") or (
        "sqlite:////tmp/rental.db" if os.getenv("VERCEL") else f"sqlite:///{BACKEND_DB_FILE}"
    )
    
    JWT_SECRET: str = os.getenv("JWT_SECRET", "your_super_secret_jwt_key_here_please_change_in_production")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 # 7 days
    
    RAZORPAY_KEY_ID: str = os.getenv("RAZORPAY_KEY_ID", "")
    RAZORPAY_KEY_SECRET: str = os.getenv("RAZORPAY_KEY_SECRET", "")

    # Initial Admin credentials
    ADMIN_EMAIL: str = os.getenv("ADMIN_EMAIL", "admin@skr.com")
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "ShriKrishna@2026!")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

if settings.DATABASE_URL == "sqlite:///./rental.db":
    settings.DATABASE_URL = f"sqlite:///{BACKEND_DB_FILE}"

# Pin the Postgres driver to psycopg2 (the one in requirements.txt). SQLAlchemy 2.1+
# maps a bare postgresql:// URL to psycopg v3, which is not installed and crashes startup.
for _prefix in ("postgres://", "postgresql://"):
    if settings.DATABASE_URL and settings.DATABASE_URL.startswith(_prefix):
        settings.DATABASE_URL = "postgresql+psycopg2://" + settings.DATABASE_URL[len(_prefix):]
        break

