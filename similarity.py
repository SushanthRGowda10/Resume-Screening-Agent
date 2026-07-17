import logging
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

logger = logging.getLogger(__name__)

def calculate_tfidf_similarity(resume_text: str, jd_text: str) -> float:
    """
    Computes TF-IDF and Cosine Similarity between resume text and JD text.
    Returns a float score in the range [0.0, 100.0].
    """
    if not resume_text.strip() or not jd_text.strip():
        logger.warning("Empty resume text or job description text provided for similarity scoring.")
        return 0.0

    try:
        # We fit on both the JD and the resume
        documents = [jd_text, resume_text]
        vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
        tfidf_matrix = vectorizer.fit_transform(documents)
        
        # tfidf_matrix[0] is JD vector, tfidf_matrix[1] is resume vector
        similarity = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]
        
        # Scale to 0 - 100
        score = float(similarity * 100.0)
        
        # Clip to [0, 100] just in case of precision issues
        return max(0.0, min(100.0, score))
    except Exception as e:
        logger.error(f"Error computing TF-IDF similarity: {e}", exc_info=True)
        return 0.0
