"""
database.py - SQLite Database Configuration using SQLAlchemy
"""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Support DATABASE_URL (e.g. PostgreSQL) or DB_PATH (e.g. Render Persistent Disk) with local SQLite fallback
DB_PATH = Path(os.getenv("DB_PATH", str(Path(__file__).resolve().parent / "road_health.db")))
_env_db_url = os.getenv("DATABASE_URL", "").strip()
if _env_db_url:
    if _env_db_url.startswith("postgres://"):
        _env_db_url = _env_db_url.replace("postgres://", "postgresql://", 1)
    SQLALCHEMY_DATABASE_URL = _env_db_url
    engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
else:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"
    # check_same_thread=False is needed for SQLite when used with multi-threaded FastAPI
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency that yields an isolated DB session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
