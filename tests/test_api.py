import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app, get_db
from app.database import Base
from app.models import JobStatus
import time

from unittest.mock import patch
from app.services import jobs

# ... (imports)

# Setup test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Patch SessionLocal in jobs service to use test db
jobs.SessionLocal = TestingSessionLocal

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the SEO Content Generation Agent API. Visit /docs for Swagger UI."}

def test_create_and_check_job():
    # 1. Create Job
    payload = {
        "topic": "test topic",
        "target_word_count": 500,
        "language": "english"
    }
    response = client.post("/api/v1/articles", json=payload)
    assert response.status_code == 202
    data = response.json()
    assert "id" in data
    assert data["status"] == JobStatus.PENDING
    job_id = data["id"]

    # 2. Check Status (Polling)
    # Wait a bit for the background thread to pick it up
    max_retries = 10
    for _ in range(max_retries):
        response = client.get(f"/api/v1/jobs/{job_id}")
        assert response.status_code == 200
        data = response.json()
        if data["status"] in [JobStatus.COMPLETED, JobStatus.FAILED]:
            break
        time.sleep(1)
    
    assert data["status"] == JobStatus.COMPLETED
    assert data["result"] is not None
    assert data["result"]["title"] == "The Complete Guide to test topic"
    assert len(data["result"]["content"]) > 0

def test_get_nonexistent_job():
    response = client.get("/api/v1/jobs/nonexistent-id")
    assert response.status_code == 404
