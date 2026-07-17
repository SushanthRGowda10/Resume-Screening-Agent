# Candidate Scoring Methodology

To achieve high screening accuracy and avoid "black-box" decision-making, the Resume Screening Agent uses a **hybrid blended scoring formula** that combines Large Language Model (LLM) semantic reasoning with a classic TF-IDF Cosine Similarity keyword check.

---

## The Hybrid Blending Formula

The final candidate suitability score is computed using the following equation:

$$Final\ Score = \alpha \times LLM\ Score + (1 - \alpha) \times Similarity\ Score$$

### Parameters:
1. **$LLM\ Score$ (Weight: $\alpha = 0.7$ by default)**
   - **Range**: $0 - 100$
   - **Method**: Evaluated by the **Groq Llama 3** model. The LLM reads the structured candidate profile (extracted name, skills list, years of experience, education) and the raw Job Description.
   - **Why**: LLMs are excellent at semantic understanding. They can judge whether a candidate's experience level matches (e.g., distinguishing senior developers from juniors), evaluate transferable skills, and check whether their degree matches the requirements.
   - **Risk**: LLMs can be non-deterministic or hallucinate details.

2. **$Similarity\ Score$ (Weight: $1 - \alpha = 0.3$ by default)**
   - **Range**: $0 - 100$
   - **Method**: Calculated locally using scikit-learn's `TfidfVectorizer` (with English stop words removed) and `cosine_similarity`.
   - **Why**: TF-IDF (Term Frequency-Inverse Document Frequency) measures the overlap of unique vocabulary terms. It acts as an objective, fully deterministic mathematical cross-check to verify keyword relevance.
   - **Risk**: Lacks contextual understanding (e.g., might penalize a resume that uses the term "NLP" instead of "Natural Language Processing").

---

## Blending Rationale: Why this prevents hallucinations

By blending these two metrics:
- **Grounding the LLM**: If the LLM mistakenly assigns a high score to a completely unrelated resume (a hallucination), the $Similarity\ Score$ will remain near zero because the text vocabulary shares no overlap with the job description. This pulls the blended final score down.
- **Rewarding Exact Terminology**: Candidates who have the exact tech stack terms required by the JD receive a natural bump in TF-IDF cosine similarity.
- **Handling Context**: Candidates who describe their projects semantically (but might use slightly different vocabulary) are still captured by the LLM score, preventing they get filtered out by naive keyword matches alone.

---

## Tie-Breaking Logic

In case multiple candidates receive similar or identical scores, the system breaks ties in the following order:

1. **Blended Final Score** (Descending) — primary ranking metric.
2. **LLM Score** (Descending) — prioritizes the candidate with the superior qualitative and semantic fit.
3. **Candidate Name** (Alphabetical, Ascending) — deterministic final tie-breaker.
