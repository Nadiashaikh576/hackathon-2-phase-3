from sqlmodel import create_engine, Session
from contextlib import contextmanager
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://username:password@localhost:5432/todo_chatbot")

# Create engine
engine = create_engine(DATABASE_URL, echo=True)  # Set echo=False in production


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


def init_db():
    """Initialize the database tables"""
    from models import SQLModel
    SQLModel.metadata.create_all(engine)