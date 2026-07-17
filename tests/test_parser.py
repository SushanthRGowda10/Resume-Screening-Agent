import os
import pytest
from unittest.mock import MagicMock
from resume_parser import extract_raw_text, parse_resume_text

def test_extract_raw_text_txt():
    # Test text extraction from TXT
    filepath = os.path.join("data", "resumes", "resume_03_carol_analyst.txt")
    assert os.path.exists(filepath), "Mock TXT resume file must exist"
    
    text = extract_raw_text(filepath)
    assert "Carol Analyst" in text
    assert "carol.analyst@example.com" in text
    assert "Data Analyst" in text

def test_extract_raw_text_pdf():
    # Test text extraction from PDF
    filepath = os.path.join("data", "resumes", "resume_01_alice_dev.pdf")
    assert os.path.exists(filepath), "Mock PDF resume file must exist"
    
    text = extract_raw_text(filepath)
    assert "Alice Developer" in text or "alice.dev@example.com" in text
    assert "Senior Software Engineer" in text

def test_extract_raw_text_docx():
    # Test text extraction from DOCX
    filepath = os.path.join("data", "resumes", "resume_02_bob_coder.docx")
    assert os.path.exists(filepath), "Mock DOCX resume file must exist"
    
    text = extract_raw_text(filepath)
    assert "Bob Coder" in text or "bob.coder@example.com" in text
    assert "Django" in text

def test_parse_resume_text_success():
    # Mock Groq Client
    mock_client = MagicMock()
    mock_choice = MagicMock()
    mock_choice.message.content = (
        '{"name": "Alice Developer", "email": "alice.dev@example.com", '
        '"skills": ["Python", "FastAPI"], "years_of_experience": 6.5, '
        '"education": ["BS in Computer Science"]}'
    )
    mock_response = MagicMock()
    mock_response.choices = [mock_choice]
    mock_client.chat.completions.create.return_value = mock_response
    
    parsed = parse_resume_text("Mock raw text content", client=mock_client)
    
    assert parsed["name"] == "Alice Developer"
    assert parsed["email"] == "alice.dev@example.com"
    assert "Python" in parsed["skills"]
    assert parsed["years_of_experience"] == 6.5
    assert parsed["education"] == ["BS in Computer Science"]
    
    # Assert client was called correctly
    mock_client.chat.completions.create.assert_called_once()

def test_parse_resume_text_malformed_json_retry():
    # Mock Groq Client to return invalid JSON, then valid JSON
    mock_client = MagicMock()
    
    mock_choice_1 = MagicMock()
    mock_choice_1.message.content = "Malformed response, not valid JSON"
    
    mock_choice_2 = MagicMock()
    mock_choice_2.message.content = (
        '{"name": "Bob Coder", "email": "bob.coder@example.com", '
        '"skills": ["Python"], "years_of_experience": 5.0, '
        '"education": []}'
    )
    
    mock_response_1 = MagicMock()
    mock_response_1.choices = [mock_choice_1]
    
    mock_response_2 = MagicMock()
    mock_response_2.choices = [mock_choice_2]
    
    mock_client.chat.completions.create.side_effect = [mock_response_1, mock_response_2]
    
    parsed = parse_resume_text("Mock text", client=mock_client)
    
    assert parsed["name"] == "Bob Coder"
    assert parsed["years_of_experience"] == 5.0
    assert mock_client.chat.completions.create.call_count == 2
