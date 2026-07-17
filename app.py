import os
import shutil
import logging
from typing import List
from fastapi import FastAPI, Request, File, UploadFile, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from groq import Groq

# Import agent modules
from resume_parser import extract_raw_text, parse_resume_text
from similarity import calculate_tfidf_similarity
from scorer import get_llm_evaluation, blend_scores
from ranker import rank_candidates

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("resume_screening_web")

app = FastAPI(title="Resume Screening Agent API")

# Setup templates directory
templates = Jinja2Templates(directory="templates")

# Configure API Keys
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

# Setup Groq Client (None triggers local mock fallback)
groq_client = None
if GROQ_API_KEY and GROQ_API_KEY.strip() not in ("", "your_groq_api_key_here"):
    try:
        groq_client = Groq(api_key=GROQ_API_KEY)
        logger.info("Web App: Groq API successfully configured for Live Mode.")
    except Exception as e:
        logger.error(f"Web App: Failed to initialize Groq Client: {e}. Defaulting to Demo Mock Mode.")
else:
    logger.warning("Web App: GROQ_API_KEY is missing or placeholder. Running in OFFLINE DEMO MOCK MODE.")

TEMP_DIR = "temp_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def get_dashboard(request: Request):
    """Serves the main recruiter dashboard UI."""
    default_jd = ""
    jd_path = os.path.join("data", "job_description.txt")
    if os.path.exists(jd_path):
        with open(jd_path, "r", encoding="utf-8") as f:
            default_jd = f.read()
            
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"default_jd": default_jd, "model": GROQ_MODEL}
    )

@app.post("/screen")
async def screen_resumes(
    job_description: str = Form(...),
    alpha: float = Form(0.7),
    resumes: List[UploadFile] = File(...)
):
    """
    Accepts resumes and job description, parses and scores candidates,
    and returns a ranked shortlist in JSON format.
    """
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job Description cannot be empty.")
    if not resumes or len(resumes) == 0 or (len(resumes) == 1 and resumes[0].filename == ""):
        raise HTTPException(status_code=400, detail="Please upload at least one resume file.")

    processed_candidates = []

    for file in resumes:
        filename = file.filename
        logger.info(f"Web App: Processing uploaded file: {filename}")
        
        # Save file temporarily
        temp_filepath = os.path.join(TEMP_DIR, filename)
        try:
            with open(temp_filepath, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            # 1. Extract raw text
            raw_text = extract_raw_text(temp_filepath)
            if not raw_text.strip():
                logger.warning(f"Web App: Extracted text from {filename} was empty. Skipping.")
                continue

            # 2. Parse structured candidate details (runs locally if groq_client is None)
            candidate_profile = parse_resume_text(raw_text, client=groq_client, model=GROQ_MODEL)
            candidate_name = candidate_profile.get("name", "Unknown")

            # 3. Calculate TF-IDF Cosine Similarity (always local)
            similarity_score = calculate_tfidf_similarity(raw_text, job_description)

            # 4. Evaluate fit (runs locally if groq_client is None)
            evaluation = get_llm_evaluation(
                candidate_profile=candidate_profile,
                jd_text=job_description,
                client=groq_client,
                model=GROQ_MODEL,
                tavily_key=TAVILY_API_KEY
            )
            llm_score = evaluation.get("llm_score", 0)

            # 5. Blend scores
            final_score = blend_scores(llm_score, similarity_score, alpha=alpha)

            # Store results
            processed_candidates.append({
                "name": candidate_name,
                "email": candidate_profile.get("email", "Unknown"),
                "skills": candidate_profile.get("skills", []),
                "years_of_experience": candidate_profile.get("years_of_experience", 0.0),
                "education": candidate_profile.get("education", []),
                "llm_score": llm_score,
                "similarity_score": round(similarity_score, 2),
                "final_score": final_score,
                "justification": evaluation.get("justification", "No justification provided."),
                "matched_skills": evaluation.get("matched_skills", []),
                "missing_skills": evaluation.get("missing_skills", []),
                "resume_file": filename
            })

        except Exception as e:
            logger.error(f"Web App: Failed to screen resume {filename}: {e}", exc_info=True)
            # Skip this candidate but keep processing the others
        finally:
            # Clean up temp file
            if os.path.exists(temp_filepath):
                os.remove(temp_filepath)

    if not processed_candidates:
        raise HTTPException(
            status_code=500, 
            detail="Failed to parse and score any of the uploaded resumes. Please check file formats."
        )

    # Rank Candidates
    ranked_candidates = rank_candidates(processed_candidates)
    return {"status": "success", "candidates": ranked_candidates}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
