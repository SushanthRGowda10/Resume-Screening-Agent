import os
import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_get_dashboard():
    # Test that the dashboard renders correctly
    response = client.get("/")
    assert response.status_code == 200
    assert "Rooman AI ATS" in response.text
    assert "Screening Settings" in response.text

def test_screen_resumes_missing_jd():
    # Test error when job description is empty
    with open(os.path.join("data", "resumes", "resume_03_carol_analyst.txt"), "rb") as f:
        response = client.post(
            "/screen",
            data={"job_description": "   ", "alpha": 0.7},
            files={"resumes": ("resume_03_carol_analyst.txt", f, "text/plain")}
        )
    assert response.status_code == 400
    assert "Job Description cannot be empty" in response.json()["detail"]

def test_screen_resumes_missing_files():
    # Test error when no files are uploaded
    response = client.post(
        "/screen",
        data={"job_description": "Python Developer FastAPI", "alpha": 0.7},
        files={}
    )
    # FastAPI returns 422 if files are missing because they are required parameters,
    # or our endpoint validation checks it and raises 400/422.
    assert response.status_code in (400, 422)

def test_screen_resumes_success_mock():
    # Test successful offline screening of a candidate resume
    resume_path = os.path.join("data", "resumes", "resume_03_carol_analyst.txt")
    assert os.path.exists(resume_path), "Test resume must exist"

    with open(resume_path, "rb") as f:
        response = client.post(
            "/screen",
            data={"job_description": "Python Developer with SQL database skills", "alpha": 0.7},
            files={"resumes": ("resume_03_carol_analyst.txt", f, "text/plain")}
        )
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert len(data["candidates"]) == 1
    
    candidate = data["candidates"][0]
    assert candidate["name"] == "Carol Analyst"
    assert candidate["email"] == "carol.analyst@example.com"
    assert "Python" in candidate["skills"]
    assert candidate["final_score"] > 0
    assert "llm_score" in candidate
    assert "similarity_score" in candidate
