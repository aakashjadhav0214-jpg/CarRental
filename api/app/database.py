from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import settings

from sqlalchemy.pool import StaticPool

if settings.DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False, "timeout": 30},
        poolclass=StaticPool,
        pool_pre_ping=True
    )
else:
    # Postgres (e.g. Neon). Neon closes idle connections, so recycle them and
    # check before use; on Vercel each invocation is short-lived, so skip pooling.
    import os
    from sqlalchemy.pool import NullPool
    pg_kwargs = {"pool_pre_ping": True}
    if os.getenv("VERCEL"):
        pg_kwargs["poolclass"] = NullPool
    else:
        pg_kwargs.update(pool_size=5, max_overflow=5, pool_recycle=300)
    engine = create_engine(settings.DATABASE_URL, **pg_kwargs)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
