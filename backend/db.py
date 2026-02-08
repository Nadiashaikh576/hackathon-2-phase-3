from sqlmodel import SQLModel, create_engine, Session
from contextlib import contextmanager
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://username:password@localhost:5432/todo_chatbot_db")

# Create engine
engine = create_engine(DATABASE_URL, echo=True)  # Set echo=False in production


def SessionLocal():
    """Return a new database session"""
    return Session(engine)


def get_session():
    """Get a database session"""
    with Session(engine) as session:
        yield session


@contextmanager
def get_db_session():
    """Context manager for database sessions"""
    session = Session(engine)
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def create_db_and_tables():
    """Initialize the database tables"""
    SQLModel.metadata.create_all(engine)