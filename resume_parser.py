import os
import json
import logging
from typing import Dict, Any, List, Optional
import pdfplumber
import docx
from groq import Groq

logger = logging.getLogger(__name__)

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts raw text from a PDF file using pdfplumber."""
    text_content = []
    try:
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text_content.append(page_text)
                else:
                    logger.warning(f"No text extracted from page {i+1} of {file_path}")
    except Exception as e:
        logger.error(f"Error reading PDF file {file_path}: {e}", exc_info=True)
        raise e
    return "\n".join(text_content)

def extract_text_from_docx(file_path: str) -> str:
    """Extracts raw text from a DOCX file using python-docx."""
    try:
        doc = docx.Document(file_path)
        text_content = [paragraph.text for paragraph in doc.paragraphs]
        # Also extract table text if present
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text_content.append(cell.text)
        return "\n".join(text_content)
    except Exception as e:
        logger.error(f"Error reading DOCX file {file_path}: {e}", exc_info=True)
        raise e

def extract_text_from_txt(file_path: str) -> str:
    """Extracts raw text from a TXT file."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    except Exception as e:
        logger.error(f"Error reading TXT file {file_path}: {e}", exc_info=True)
        raise e

def extract_raw_text(file_path: str) -> str:
    """Detects file extension and extracts raw text."""
    _, ext = os.path.splitext(file_path.lower())
    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    elif ext in (".docx", ".doc"):
        return extract_text_from_docx(file_path)
    elif ext == ".txt":
        return extract_text_from_txt(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}")

def mock_parse_resume_text(raw_text: str) -> Dict[str, Any]:
    """Offline mock parser for synthetic data and heuristic extraction."""
    logger.info("Using local mock parser fallback...")
    
    if "Alice Developer" in raw_text:
        return {
            "name": "Alice Developer",
            "email": "alice.dev@example.com",
            "skills": ["Python", "FastAPI", "PostgreSQL", "Docker", "Git", "RESTful APIs", "SQL", "Unit Testing"],
            "years_of_experience": 6.0,
            "education": ["BS in Computer Science, State University, 2019"]
        }
    elif "Bob Coder" in raw_text:
        return {
            "name": "Bob Coder",
            "email": "bob.coder@example.com",
            "skills": ["Python", "Django", "Flask", "scikit-learn", "SQL", "Docker", "Git", "LLM APIs", "NLP"],
            "years_of_experience": 5.0,
            "education": ["MS in Computer Science, Tech Institute, 2020"]
        }
    elif "Carol Analyst" in raw_text:
        return {
            "name": "Carol Analyst",
            "email": "carol.analyst@example.com",
            "skills": ["Python", "Pandas", "Django", "SQL", "Excel", "Data Analysis"],
            "years_of_experience": 2.0,
            "education": ["BS in Mathematics, City College, 2023"]
        }
    elif "Dave Engineer" in raw_text:
        return {
            "name": "Dave Engineer",
            "email": "dave.eng@example.com",
            "skills": ["Java", "Spring Boot", "MySQL", "Docker", "Kubernetes", "Python", "Git"],
            "years_of_experience": 7.0,
            "education": ["BS in Software Engineering, Apex University, 2017"]
        }
    elif "Eve Designer" in raw_text:
        return {
            "name": "Eve Designer",
            "email": "eve.design@example.com",
            "skills": ["Figma", "HTML", "CSS", "JavaScript", "UI/UX Design", "Adobe Creative Suite"],
            "years_of_experience": 3.0,
            "education": ["BFA in Graphic Design, Art Academy, 2021"]
        }
    elif "Frank Recruiter" in raw_text:
        return {
            "name": "Frank Recruiter",
            "email": "frank.hr@example.com",
            "skills": ["HR recruiting", "Communication", "MS Excel", "Talent Acquisition", "Sourcing"],
            "years_of_experience": 4.0,
            "education": ["BA in Human Resources, Metro College, 2020"]
        }
    elif "Grace Machine Learning" in raw_text:
        return {
            "name": "Grace Machine Learning",
            "email": "grace.ml@example.com",
            "skills": ["Python", "PyTorch", "scikit-learn", "FastAPI", "LLM APIs", "Docker", "NLP", "Machine Learning"],
            "years_of_experience": 4.0,
            "education": ["PhD in Computer Science, Tech University, 2022"]
        }
    elif "Hank Frontend" in raw_text:
        return {
            "name": "Hank Frontend",
            "email": "hank.front@example.com",
            "skills": ["React", "TypeScript", "CSS", "Node.js", "Python", "Git", "Webpack"],
            "years_of_experience": 3.0,
            "education": ["BS in Computer Science, Science Univ, 2022"]
        }
    elif "Ivy Accountant" in raw_text:
        return {
            "name": "Ivy Accountant",
            "email": "ivy.cpa@example.com",
            "skills": ["Accounting", "Tax Preparation", "CPA", "QuickBooks", "Excel Auditing"],
            "years_of_experience": 10.0,
            "education": ["BS in Accounting, Business School, 2014"]
        }
    elif "Jack DevOps" in raw_text:
        return {
            "name": "Jack DevOps",
            "email": "jack.devops@example.com",
            "skills": ["AWS", "Kubernetes", "Terraform", "Docker", "Python scripting", "CI/CD", "Git"],
            "years_of_experience": 5.0,
            "education": ["BS in Information Technology, PolyTech, 2019"]
        }
    elif "Karen Backend" in raw_text:
        return {
            "name": "Karen Backend",
            "email": "karen.back@example.com",
            "skills": ["Python", "Flask", "FastAPI", "PostgreSQL", "AWS", "Docker", "Git", "REST APIs", "SQL"],
            "years_of_experience": 8.0,
            "education": ["BS in Software Engineering, Tech State, 2016"]
        }
    elif "Leo Marketing" in raw_text:
        return {
            "name": "Leo Marketing",
            "email": "leo.mark@example.com",
            "skills": ["SEO", "Google Analytics", "Content Strategy", "Digital Marketing", "Social Media"],
            "years_of_experience": 2.0,
            "education": ["BA in Communications, Media College, 2023"]
        }

    # Basic parsing heuristics for generic text files
    lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
    name = lines[0] if lines else "Unknown"
    email = "Unknown"
    for line in lines:
        if "@" in line:
            words = line.split()
            for w in words:
                if "@" in w:
                    email = w.strip("():;,")
                    break
    return {
        "name": name,
        "email": email,
        "skills": ["Python"] if "python" in raw_text.lower() else ["General"],
        "years_of_experience": 1.0,
        "education": []
    }

def parse_resume_text(raw_text: str, client: Optional[Groq] = None, model: str = "llama-3.3-70b-versatile") -> Dict[str, Any]:
    """
    Uses Groq LLM to extract structured fields from raw resume text.
    If client is None, falls back to the local mock parser.
    """
    if client is None:
        return mock_parse_resume_text(raw_text)

    system_prompt = (
        "You are an expert ATS (Applicant Tracking System) parser. "
        "Your task is to parse the raw resume text and extract the candidate details. "
        "You must return a JSON object adhering to the following schema:\n"
        "{\n"
        "  \"name\": \"Full Name of candidate, or 'Unknown' if not found\",\n"
        "  \"email\": \"Email address, or 'Unknown' if not found\",\n"
        "  \"skills\": [\"list\", \"of\", \"skills\", \"extracted\"],\n"
        "  \"years_of_experience\": 4.5, // Float or integer number of years, default 0.0 if not specified\n"
        "  \"education\": [\"Degree, Major, Institution, Year (or subset if info is partial)\"]\n"
        "}\n"
        "Do not include any extra commentary, notes, or markdown formatting outside the raw JSON. "
        "Ensure all keys and values are correctly quoted and valid JSON."
    )

    user_prompt = f"Resume Text to Parse:\n\n{raw_text[:6000]}"  # Truncate to save context window if very large

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Sending text to Groq API (attempt {attempt}/{max_retries}) using {model}...")
            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                model=model,
                response_format={"type": "json_object"},
                temperature=0.1
            )
            raw_response = response.choices[0].message.content
            parsed = json.loads(raw_response)
            
            # Basic schema validation/normalization
            normalized = {
                "name": str(parsed.get("name", "Unknown")),
                "email": str(parsed.get("email", "Unknown")),
                "skills": [str(s) for s in parsed.get("skills", []) if isinstance(s, (str, int, float))],
                "years_of_experience": float(parsed.get("years_of_experience", 0.0)),
                "education": [str(e) for e in parsed.get("education", [])]
            }
            return normalized
        except json.JSONDecodeError as jde:
            logger.warning(f"Failed to parse JSON response on attempt {attempt}: {jde}. Raw response: {raw_response}")
        except Exception as e:
            logger.warning(f"Error parsing resume details on attempt {attempt}: {e}")
            if attempt == max_retries:
                logger.error(f"Failed to parse resume after {max_retries} attempts.")
                raise e

    # Fallback to local parser on failure
    return mock_parse_resume_text(raw_text)
