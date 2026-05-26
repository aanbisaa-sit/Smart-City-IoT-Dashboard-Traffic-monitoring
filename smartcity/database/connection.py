"""Database connection."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from smartcity.config.settings import get_settings

class Base(DeclarativeBase):
    pass

def get_engine(url=None):
    return create_engine(url or get_settings().database_url, pool_size=10, max_overflow=20)

def get_session_factory(engine=None):
    return sessionmaker(bind=engine or get_engine(), expire_on_commit=False)

def get_db():
    f = get_session_factory()
    db = f()
    try: yield db
    finally: db.close()
