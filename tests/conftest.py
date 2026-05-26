"""Test fixtures."""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from smartcity.database.connection import Base, get_db
from smartcity.main import app

@pytest.fixture
def db_engine():
    e = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(e)
    return e

@pytest.fixture
def db_session(db_engine):
    S = sessionmaker(bind=db_engine)
    s = S(); yield s; s.close()

@pytest.fixture
def client(db_engine):
    from fastapi.testclient import TestClient
    S = sessionmaker(bind=db_engine)
    def override():
        s = S(); yield s; s.close()
    app.dependency_overrides[get_db] = override
    with TestClient(app) as c: yield c
    app.dependency_overrides.clear()
