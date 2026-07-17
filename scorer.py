import json
import os
import logging
from typing import Dict, Any, List, Optional
from groq import Groq

logger = logging.getLogger(__name__)

def enrich_candidate_profile_with_search(skills: List[str], tavily_key: Optional[str]) -> str:
    """
    Uses the Tavily API to look up information on candidate skills.
    This helps the LLM recognize unfamiliar technologies, libraries, or acronyms.
    """
    if not tavily_key or not skills:
        return ""
    
    try:
        from tavily import TavilyClient
        tavily = TavilyClient(api_key=tavily_key)
        
        # Look up definitions for up to 2 skills to keep calls fast and respect API limits
        explanations = []
        for skill in skills[:2]:
            if len(skill.strip()) < 2:
                continue
            logger.info(f"Querying Tavily for technology enrichment: {skill}")
            response = tavily.search(query=f"What is the software technology {skill} used for?", max_results=1)
            results = response.get("results", [])
            if results:
                snippet = results[0].get("snippet", "")
                explanations.append(f"- {skill}: {snippet}")
        
        if explanations:
            return "\nWeb Search Enrichment Info:\n" + "\n".join(explanations)
    except Exception as e:
        logger.warning(f"Failed to enrich candidate profile with Tavily: {e}")
    return ""

def get_mock_evaluation(name: str) -> Dict[str, Any]:
    """Generates realistic mock scores for synthetic resumes matching the backend JD."""
    logger.info(f"Generating local mock LLM evaluation for {name}...")
    
    evaluations = {
        "Alice Developer": {
            "llm_score": 95,
            "matched_skills": ["Python", "FastAPI", "PostgreSQL", "Docker", "Git", "RESTful APIs", "SQL", "Unit Testing"],
            "missing_skills": ["LLM APIs", "NLP", "scikit-learn"],
            "justification": "Alice is a highly experienced Python developer (6 years) with strong FastAPI, SQL, and Docker containerization expertise."
        },
        "Bob Coder": {
            "llm_score": 90,
            "matched_skills": ["Python", "Django", "Flask", "scikit-learn", "SQL", "Docker", "Git", "LLM APIs", "NLP"],
            "missing_skills": ["FastAPI"],
            "justification": "Bob holds an MS in CS, 5 years of experience, and has excellent Python backend alignment with direct generative AI integrations."
        },
        "Carol Analyst": {
            "llm_score": 55,
            "matched_skills": ["Python", "Django", "SQL", "Git"],
            "missing_skills": ["FastAPI", "Docker", "LLM APIs", "RESTful APIs"],
            "justification": "Carol has some Python/Django scripting but her profile is focused on spreadsheet data analysis rather than senior backend web systems."
        },
        "Dave Engineer": {
            "llm_score": 65,
            "matched_skills": ["Python", "Docker", "Git"],
            "missing_skills": ["FastAPI", "PostgreSQL", "LLM APIs", "RESTful APIs"],
            "justification": "Dave is a senior developer (7 years) but is heavily Java/Spring Boot focused. While he knows Python, he lacks Python backend frameworks."
        },
        "Eve Designer": {
            "llm_score": 10,
            "matched_skills": [],
            "missing_skills": ["Python", "FastAPI", "Django", "PostgreSQL", "Docker", "LLM APIs"],
            "justification": "Eve is a UI/UX Designer. She lacks backend database, programming, and AI integrations experience required for this role."
        },
        "Frank Recruiter": {
            "llm_score": 5,
            "matched_skills": [],
            "missing_skills": ["Python", "FastAPI", "Django", "PostgreSQL", "Docker", "LLM APIs", "Git"],
            "justification": "Frank is an HR Specialist and talent acquisition manager with no software programming or technical backend background."
        },
        "Grace Machine Learning": {
            "llm_score": 98,
            "matched_skills": ["Python", "PyTorch", "scikit-learn", "FastAPI", "LLM APIs", "Docker", "NLP", "Machine Learning", "Git"],
            "missing_skills": ["Django", "PostgreSQL"],
            "justification": "Grace has a PhD in CS, 4 years of ML experience, FastAPI backend skills, and direct experience integrating AI APIs."
        },
        "Hank Frontend": {
            "llm_score": 40,
            "matched_skills": ["Python", "Git"],
            "missing_skills": ["FastAPI", "Django", "PostgreSQL", "Docker", "LLM APIs", "SQL"],
            "justification": "Hank is a frontend React developer. Although he has written Python scripts, he is missing substantial backend web dev experience."
        },
        "Ivy Accountant": {
            "llm_score": 2,
            "matched_skills": [],
            "missing_skills": ["Python", "FastAPI", "Django", "PostgreSQL", "Docker", "LLM APIs", "Git"],
            "justification": "Ivy is a CPA and financial auditor with zero software development experience."
        },
        "Jack DevOps": {
            "llm_score": 70,
            "matched_skills": ["Python", "Docker", "Git"],
            "missing_skills": ["FastAPI", "Django", "PostgreSQL", "LLM APIs"],
            "justification": "Jack is a strong systems/infrastructure engineer (5 years) with container experience, but lacks web application API development focus."
        },
        "Karen Backend": {
            "llm_score": 96,
            "matched_skills": ["Python", "Flask", "FastAPI", "PostgreSQL", "Docker", "Git", "REST APIs", "SQL"],
            "missing_skills": ["LLM APIs", "scikit-learn"],
            "justification": "Karen is an outstanding senior candidate with 8 years of Python experience, FastAPI skills, and deep relational database skills."
        },
        "Leo Marketing": {
            "llm_score": 4,
            "matched_skills": [],
            "missing_skills": ["Python", "FastAPI", "Django", "PostgreSQL", "Docker", "LLM APIs", "Git"],
            "justification": "Leo is a growth marketer and SEO specialist with no programming or system development capabilities."
        }
    }
    
    return evaluations.get(name, {
        "llm_score": 50,
        "matched_skills": ["Python"],
        "missing_skills": ["FastAPI", "Docker"],
        "justification": "Generic profile. Matches Python but lacks specialized framework experience."
    })

def get_llm_evaluation(
    candidate_profile: Dict[str, Any], 
    jd_text: str, 
    client: Optional[Groq] = None, 
    model: str = "llama-3.3-70b-versatile",
    tavily_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    Sends candidate structured profile and raw Job Description to Groq LLM.
    Returns LLM score (0-100), matched/missing skills, and short justification.
    If client is None, falls back to pre-defined evaluation mappings.
    """
    if client is None:
        return get_mock_evaluation(candidate_profile.get("name", "Unknown"))

    system_prompt = (
        "You are an expert technical recruiter. You will evaluate a candidate's resume profile against a Job Description (JD).\n"
        "Analyze how well their skills, experience, and education fit the role. Provide:\n"
        "1. An integer score between 0 and 100 representing their alignment (100 being a perfect match).\n"
        "2. A list of skills from the candidate profile that match the JD.\n"
        "3. A list of key skills or requirements from the JD that are missing in the candidate's profile.\n"
        "4. A short (1-2 sentences) objective justification for the score.\n\n"
        "You must return your response as a JSON object adhering to this schema:\n"
        "{\n"
        "  \"llm_score\": 85, // Integer between 0 and 100\n"
        "  \"matched_skills\": [\"Python\", \"SQL\"],\n"
        "  \"missing_skills\": [\"Kubernetes\", \"Go\"],\n"
        "  \"justification\": \"A brief summary of the alignment and gaps.\"\n"
        "}\n"
        "Return ONLY the raw JSON object. Do not include any formatting or other text."
    )

    # Perform web search lookup enrichment if key is present
    enrichment_info = ""
    candidate_skills = candidate_profile.get("skills", [])
    if tavily_key and candidate_skills:
        enrichment_info = enrich_candidate_profile_with_search(candidate_skills, tavily_key)

    user_content = (
        f"JOB DESCRIPTION:\n{jd_text[:4000]}\n\n"
        f"CANDIDATE PROFILE:\n"
        f"Name: {candidate_profile.get('name', 'Unknown')}\n"
        f"Years of Experience: {candidate_profile.get('years_of_experience', 0.0)}\n"
        f"Skills: {', '.join(candidate_skills)}\n"
        f"Education: {', '.join(candidate_profile.get('education', []))}\n"
        f"{enrichment_info}\n"
    )

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Requesting LLM evaluation from Groq (attempt {attempt}/{max_retries}) using {model}...")
            response = client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content}
                ],
                model=model,
                response_format={"type": "json_object"},
                temperature=0.2
            )
            raw_response = response.choices[0].message.content
            parsed = json.loads(raw_response)

            # Validate structure & boundary checks
            llm_score = parsed.get("llm_score", 0)
            if not isinstance(llm_score, (int, float)):
                llm_score = 0
            llm_score = int(max(0, min(100, llm_score)))

            return {
                "llm_score": llm_score,
                "matched_skills": [str(s) for s in parsed.get("matched_skills", [])],
                "missing_skills": [str(s) for s in parsed.get("missing_skills", [])],
                "justification": str(parsed.get("justification", "No justification provided."))
            }
        except json.JSONDecodeError as jde:
            logger.warning(f"Failed to parse LLM evaluation JSON on attempt {attempt}: {jde}. Raw response: {raw_response}")
        except Exception as e:
            logger.warning(f"Error getting LLM evaluation on attempt {attempt}: {e}")
            if attempt == max_retries:
                logger.error(f"Failed to get LLM evaluation after {max_retries} attempts.")
                raise e

    # Fallback to local evaluation on failure
    return get_mock_evaluation(candidate_profile.get("name", "Unknown"))

def blend_scores(llm_score: float, similarity_score: float, alpha: float = 0.7) -> float:
    """
    Blends the LLM evaluation score and the quantitative similarity score.
    Formula:
        Final Score = alpha * LLM Score + (1 - alpha) * Similarity Score
    
    Parameters:
        llm_score (float): The candidate alignment score from the LLM (0-100).
        similarity_score (float): Cosine similarity score from TF-IDF vectors (0-100).
        alpha (float): Weights parameter (0.0 <= alpha <= 1.0). Default is 0.7.
    """
    if not (0.0 <= alpha <= 1.0):
        logger.warning(f"Invalid alpha value {alpha} provided. Resetting to default 0.7.")
        alpha = 0.7

    blended = (alpha * llm_score) + ((1.0 - alpha) * similarity_score)
    return round(blended, 2)
