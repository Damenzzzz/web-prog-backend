import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.llm import load_env

load_env()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://zhibek:zhibek@localhost:5433/zhibek").strip()
# Хостинги выдают postgres:// или postgresql:// без драйвера; postgres:// SQLAlchemy не знает, а 2.0 ищет psycopg2.
DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1).replace("postgresql://", "postgresql+psycopg://", 1)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
