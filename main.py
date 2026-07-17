import os
import sys
import logging
import argparse
from typing import List, Dict, Any
from dotenv import load_dotenv
from groq import Groq

# Import agent modules
from resume_parser import extract_raw_text, parse_resume_text
from similarity import calculate_tfidf_similarity
from scorer import get_llm_evaluation, blend_scores
from ranker import rank_candidates, save_rankings_csv, save_rankings_json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("resume_screening_agent")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Resume Screening Agent - Rank candidates against a Job Description."
    )
    parser.add_argument(
        "--jd",
        type=str,
        default=os.path.join("data", "job_description.txt"),
        help="Path to the Job Description text file."
    )
    parser.add_argument(
        "--resumes",
        type=str,
        default=os.path.join("data", "resumes"),
        help="Path to the directory containing candidate resumes."
    )
    parser.add_argument(
        "--out",
        type=str,
        default="output",
        help="Directory where output ranking reports will be written."
    )
    parser.add_argument(
        "--alpha",
        type=float,
        default=0.7,
        help="Weight parameter for score blending: final = alpha*LLM + (1-alpha)*Sim. (0.0 <= alpha <= 1.0)"
    )
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Groq model to use. Defaults to GROQ_MODEL in env or llama-3.3-70b-versatile."
    )
    return parser.parse_args()

def print_summary_table(ranked_candidates: List[Dict[str, Any]]) -> None:
    """Prints a neat ASCII summary table of the ranked candidates."""
    print("\n" + "="*95)
    print(f"{'RANK':<6} | {'CANDIDATE NAME':<22} | {'EXP (YRS)':<9} | {'LLM SCORE':<10} | {'SIM SCORE':<10} | {'FINAL SCORE':<11}")
    print("="*95)
    for c in ranked_candidates:
        name = c.get("name", "Unknown")[:22]
        exp = f"{c.get('years_of_experience', 0.0):.1f}"
        llm = f"{c.get('llm_score', 0)}"
        sim = f"{c.get('similarity_score', 0.0):.1f}"
        final = f"{c.get('final_score', 0.0):.2f}"
        
        print(f"{c.get('rank', 0):<6} | {name:<22} | {exp:<9} | {llm:<10} | {sim:<10} | {final:<11}")
    print("="*95 + "\n")

def main() -> None:
    # Load environment variables from .env
    load_dotenv()

    # Parse CLI Arguments
    args = parse_args()

    # Check for Groq API key and configure client
    groq_api_key = os.environ.get("GROQ_API_KEY")
    groq_client = None
    if not groq_api_key or groq_api_key.strip() in ("", "your_groq_api_key_here"):
        logger.warning(
            "GROQ_API_KEY environment variable is missing or placeholder.\n"
            "====== RUNNING IN OFFLINE DEMO MOCK MODE ======\n"
            "Resumes will be parsed and evaluated locally. To run live, set GROQ_API_KEY in your .env file."
        )
    else:
        # Initialize Groq client
        try:
            groq_client = Groq(api_key=groq_api_key)
            logger.info("Groq API successfully configured. Running in LIVE evaluation mode.")
        except Exception as e:
            logger.error(f"Failed to initialize Groq Client: {e}. Switching to OFFLINE DEMO MOCK MODE.")
            groq_client = None

    # Determine Groq Model
    model = args.model or os.environ.get("GROQ_MODEL") or "llama-3.3-70b-versatile"
    tavily_key = os.environ.get("TAVILY_API_KEY")

    # Read Job Description
    if not os.path.exists(args.jd):
        logger.error(f"Job Description file not found at: {args.jd}")
        sys.exit(1)

    try:
        with open(args.jd, "r", encoding="utf-8") as f:
            jd_text = f.read()
        logger.info(f"Loaded Job Description from {args.jd} ({len(jd_text)} characters)")
    except Exception as e:
        logger.error(f"Failed to read Job Description file: {e}")
        sys.exit(1)

    # Read resumes
    if not os.path.exists(args.resumes):
        logger.error(f"Resumes directory not found at: {args.resumes}")
        sys.exit(1)

    resume_files = []
    for root, _, files in os.walk(args.resumes):
        for file in files:
            _, ext = os.path.splitext(file.lower())
            if ext in (".pdf", ".docx", ".doc", ".txt"):
                resume_files.append(os.path.join(root, file))

    if not resume_files:
        logger.error(f"No valid resumes (.pdf, .docx, .txt) found in: {args.resumes}")
        sys.exit(1)

    logger.info(f"Found {len(resume_files)} resume(s) to process.")

    processed_candidates = []

    # Process each resume
    for idx, filepath in enumerate(resume_files, 1):
        filename = os.path.basename(filepath)
        logger.info(f"[{idx}/{len(resume_files)}] Processing {filename}...")

        try:
            # 1. Extract raw text
            raw_text = extract_raw_text(filepath)
            if not raw_text.strip():
                logger.warning(f"Extracted text from {filename} was empty. Skipping candidate.")
                continue

            # 2. Parse structured fields (using Groq if available, else mock)
            candidate_profile = parse_resume_text(raw_text, client=groq_client, model=model)
            logger.info(f"Parsed candidate name: {candidate_profile.get('name', 'Unknown')}")

            # 3. Calculate TF-IDF Cosine Similarity (always runs locally)
            similarity_score = calculate_tfidf_similarity(raw_text, jd_text)
            logger.info(f"TF-IDF Similarity Score: {similarity_score:.2f}/100")

            # 4. Evaluate (using Groq if available, else mock)
            evaluation = get_llm_evaluation(
                candidate_profile=candidate_profile,
                jd_text=jd_text,
                client=groq_client,
                model=model,
                tavily_key=tavily_key
            )
            llm_score = evaluation.get("llm_score", 0)
            logger.info(f"LLM Alignment Score: {llm_score}/100")

            # 5. Blend scores
            final_score = blend_scores(llm_score, similarity_score, alpha=args.alpha)
            logger.info(f"Blended Final Score: {final_score:.2f}/100")

            # Store candidate metadata and scores
            candidate_entry = {
                "name": candidate_profile.get("name", "Unknown"),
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
            }
            processed_candidates.append(candidate_entry)

        except Exception as e:
            logger.error(f"Failed to process resume {filename}: {e}", exc_info=True)
            # Continue to next candidate instead of failing the whole batch

    if not processed_candidates:
        logger.error("No resumes were successfully processed.")
        sys.exit(1)

    # Rank Candidates
    logger.info("Ranking candidates...")
    ranked_candidates = rank_candidates(processed_candidates)

    # Save outputs
    os.makedirs(args.out, exist_ok=True)
    csv_out_path = os.path.join(args.out, "ranked_candidates.csv")
    json_out_path = os.path.join(args.out, "ranked_candidates.json")

    save_rankings_csv(ranked_candidates, csv_out_path)
    save_rankings_json(ranked_candidates, json_out_path)

    # Print summary to console
    print_summary_table(ranked_candidates)
    logger.info(f"Processing complete. Shortlist exported to {args.out}/")

if __name__ == "__main__":
    main()
