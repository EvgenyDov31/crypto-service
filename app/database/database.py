from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# from config import DB_URL
from app.database.models import Base


DATABASE_URL = os.getenv(
    "DATABASE_URL"
)

if DATABASE_URL is None:
    raise RuntimeError(
        "DATABASE_URL is not set"
    )

engine = create_engine(DATABASE_URL)   
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

    
def get_db_session() -> sessionmaker:
    return SessionLocal()