# app/db/database.py 

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase 
from dotenv import load_dotenv
import os 

load_dotenv(".env.local")

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


class Base(DeclarativeBase):
    pass 

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()
