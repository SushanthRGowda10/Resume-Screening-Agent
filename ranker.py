import csv
import json
import os
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def rank_candidates(candidates: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Sorts candidate dicts by:
    1. final_score (descending)
    2. llm_score (descending)
    3. name (alphabetically, ascending)
    """
    try:
        ranked = sorted(
            candidates,
            key=lambda x: (
                -x.get("final_score", 0.0),
                -x.get("llm_score", 0.0),
                str(x.get("name", "")).lower()
            )
        )
        # Assign rank positions
        for idx, candidate in enumerate(ranked):
            candidate["rank"] = idx + 1
        return ranked
    except Exception as e:
        logger.error(f"Error sorting candidates: {e}", exc_info=True)
        return candidates

def save_rankings_csv(ranked_candidates: List[Dict[str, Any]], filepath: str) -> None:
    """Saves ranked candidate data into a CSV file."""
    if not ranked_candidates:
        logger.warning("No candidate data to save to CSV.")
        return

    # Ensure parent directories exist
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)

    # Standard headers for CSV
    headers = [
        "rank", "name", "email", "years_of_experience", 
        "llm_score", "similarity_score", "final_score", 
        "justification", "skills", "education"
    ]

    try:
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for cand in ranked_candidates:
                # Prepare row: format lists to comma-separated strings
                row = {
                    "rank": cand.get("rank"),
                    "name": cand.get("name"),
                    "email": cand.get("email"),
                    "years_of_experience": cand.get("years_of_experience"),
                    "llm_score": cand.get("llm_score"),
                    "similarity_score": cand.get("similarity_score"),
                    "final_score": cand.get("final_score"),
                    "justification": cand.get("justification"),
                    "skills": ", ".join(cand.get("skills", [])),
                    "education": "; ".join(cand.get("education", []))
                }
                writer.writerow(row)
        logger.info(f"Successfully saved ranked candidates to CSV: {filepath}")
    except Exception as e:
        logger.error(f"Failed to write CSV rankings to {filepath}: {e}", exc_info=True)
        raise e

def save_rankings_json(ranked_candidates: List[Dict[str, Any]], filepath: str) -> None:
    """Saves ranked candidate data into a JSON file."""
    if not ranked_candidates:
        logger.warning("No candidate data to save to JSON.")
        return

    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(ranked_candidates, f, indent=4, ensure_ascii=False)
        logger.info(f"Successfully saved ranked candidates to JSON: {filepath}")
    except Exception as e:
        logger.error(f"Failed to write JSON rankings to {filepath}: {e}", exc_info=True)
        raise e
