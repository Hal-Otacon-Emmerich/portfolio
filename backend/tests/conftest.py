import os
from pwdlib import PasswordHash

TEST_USERNAME = "admin"
TEST_PASSWORD = "test-password"
os.environ["ADMIN_USERNAME"] = TEST_USERNAME
os.environ["ADMIN_PASSWORD_HASH"] = PasswordHash.recommended().hash(TEST_PASSWORD)
os.environ["JWT_SECRET"] = "test-secret-not-for-production-0123456789"
os.environ["DATABASE_URL"] = "sqlite://"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app
from rate_limit import login_limiter

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
def _enable_foreign_keys(dbapi_conn, _):
    """Ваша PRAGMA из шага 3 — теперь для каждого соединения автоматически."""
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()

event.listen(engine, "connect", _enable_foreign_keys)
TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

@pytest.fixture
def db():
    Base.metadata.create_all(engine)
    session = TestingSession()
    yield session
    session.close()
    Base.metadata.drop_all(engine)

@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture
def auth_header(client):
    req = client.post(
        "/api/auth/login",
        data = {
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    )

    json = req.json()
    return {"Authorization": f"Bearer {json["access_token"]}"}

@pytest.fixture(autouse=True)
def clean_limiter():
    login_limiter.failures.clear()