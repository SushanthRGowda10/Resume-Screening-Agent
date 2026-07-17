import pytest
from unittest.mock import MagicMock
from scorer import blend_scores, get_llm_evaluation
from similarity import calculate_tfidf_similarity

def test_blend_scores():
    # Test typical blend (alpha = 0.7)
    # 0.7 * 80 + 0.3 * 50 = 56 + 15 = 71
    assert blend_scores(80.0, 50.0, alpha=0.7) == 71.0
    
    # Test boundary weight alpha = 1.0 (only LLM score)
    assert blend_scores(85.0, 30.0, alpha=1.0) == 85.0
    
    # Test boundary weight alpha = 0.0 (only similarity score)
    assert blend_scores(85.0, 30.0, alpha=0.0) == 30.0

    # Test invalid alpha fallback (defaults to 0.7)
    # 0.7 * 90 + 0.3 * 60 = 63 + 18 = 81
    assert blend_scores(90.0, 60.0, alpha=1.5) == 81.0
    assert blend_scores(90.0, 60.0, alpha=-0.5) == 81.0

def test_calculate_tfidf_similarity_identical():
    text = "We are seeking a Python backend developer with FastAPI and PostgreSQL."
    score = calculate_tfidf_similarity(text, text)
    # For identical documents, similarity should be approximately 100.0
    assert abs(score - 100.0) < 1e-5

def test_calculate_tfidf_similarity_empty():
    assert calculate_tfidf_similarity("", "FastAPI") == 0.0
    assert calculate_tfidf_similarity("Python", "") == 0.0

def test_calculate_tfidf_similarity_partial():
    jd = "Python FastAPI developer needed"
    resume = "Java Spring Boot engineer"
    score = calculate_tfidf_similarity(resume, jd)
    # They should have very low or 0 similarity since they don't share vocabulary terms besides common stop words
    assert score < 20.0

def test_get_llm_evaluation_success():
    # Mock Groq Client
    mock_client = MagicMock()
    mock_choice = MagicMock()
    mock_choice.message.content = (
        '{"llm_score": 92, '
        '"matched_skills": ["Python", "FastAPI", "Docker"], '
        '"missing_skills": ["Kubernetes"], '
        '"justification": "Candidate has excellent backend skills matching the job description."}'
    )
    mock_response = MagicMock()
    mock_response.choices = [mock_choice]
    mock_client.chat.completions.create.return_value = mock_response

    candidate_profile = {
        "name": "Alice Developer",
        "years_of_experience": 6,
        "skills": ["Python", "FastAPI", "Docker"],
        "education": ["BS CS"]
    }
    jd_text = "Python developer with Docker and FastAPI experience."

    evaluation = get_llm_evaluation(
        candidate_profile=candidate_profile,
        jd_text=jd_text,
        client=mock_client
    )

    assert evaluation["llm_score"] == 92
    assert "Python" in evaluation["matched_skills"]
    assert "Kubernetes" in evaluation["missing_skills"]
    assert "excellent backend skills" in evaluation["justification"]
    mock_client.chat.completions.create.assert_called_once()
