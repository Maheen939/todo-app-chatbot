"""Database connection - using SQLite for demo without PostgreSQL."""

import os
from sqlmodel import create_engine, Session, SQLModel

# Use SQLite for demo (no PostgreSQL needed)
DATABASE_URL = "sqlite:///./chatbot_demo.db"

engine = create_engine(DATABASE_URL, echo=False)


def get_session():
    with Session(engine) as session:
        yield session


def create_db_and_tables():
    """Create database tables if they don't exist."""
    SQLModel.metadata.create_all(engine)
