# System Tradeoffs & Limitations

This document describes the architectural tradeoffs and technical limitations of the Resume Screening Agent, along with suggested improvements for a production environment.

---

## 1. Text Extraction (No OCR)
- **Tradeoff**: We use `pdfplumber` to extract text from PDF documents programmatically. This is extremely fast, lightweight, and requires no external system dependencies.
- **Limitation**: If a candidate uploads a scanned PDF (where the resume is just an image), `pdfplumber` will return empty text. The system will log a warning and skip that candidate.
- **Improvement**: In a production ATS, a pre-processing step using an OCR library (e.g., `pytesseract`) or a multimodal vision LLM (e.g., Llama-Vision or Claude 3.5 Sonnet) should be integrated to parse image-based resumes.

## 2. TF-IDF vs. Semantic Embeddings
- **Tradeoff**: We use `scikit-learn`'s `TfidfVectorizer` (TF-IDF) to compute the cosine similarity score. TF-IDF runs instantly on CPU, does not require an active internet connection or GPU, and has zero financial cost.
- **Limitation**: TF-IDF is a shallow, keyword-frequency matching algorithm. It does not understand synonyms (e.g., treating "neural nets" and "deep learning" as completely separate) or negations (e.g., "no experience in Kubernetes" matches the keyword "Kubernetes").
- **Improvement**: Replacing TF-IDF with dense vector embeddings (e.g., using `sentence-transformers` with the `all-MiniLM-L6-v2` model) would provide true semantic similarity where synonyms and concepts are aligned mathematically.

## 3. Groq API Free-Tier Rate Limits
- **Tradeoff**: Groq offers ultra-low latency LPU inference for free, making it ideal for high-speed prototype iterations.
- **Limitation**: The Groq free tier is subject to strict organization rate limits (such as 30 Requests Per Minute or tokens-per-minute limits). Processing a batch of 15+ resumes simultaneously could trigger a `429 Rate Limit Exceeded` error.
- **Mitigation**: We implemented robust retry loops (up to 3 attempts with warnings) and handle failures gracefully on a per-resume basis. If a resume fails, the agent skips it and continues with the rest of the batch, rather than crashing.
- **Improvement**: A production pipeline should use Groq's paid developer tier or implement asynchronous queueing with exponential backoff delays between calls.

## 4. Context Window Truncation
- **Tradeoff**: To respect token usage limit and avoid hitting free-tier TPM limits, raw resume text is truncated to the first 6,000 characters before sending it to the parser LLM.
- **Limitation**: For exceptionally long resumes (such as academic CVs or candidates with 20+ years of detailed descriptions), some early experience or publication records might be truncated.
- **Improvement**: Introduce a chunking/summarization step, or use a larger context window model (like Llama 3.1 70B with its 128k context support) on a paid tier.

## 5. Web Search Enrichment (Tavily)
- **Tradeoff**: The Tavily API allows looking up unfamiliar acronyms or technologies. We kept this step optional so that the pipeline runs fully with or without a Tavily API key.
- **Limitation**: Incorporating web search increases pipeline execution time by making external network requests and consumes search API credits.
- **Improvement**: Cache web search results locally in a JSON file or key-value store to avoid querying the same terms multiple times across candidate resumes.
