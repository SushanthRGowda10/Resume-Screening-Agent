# Resume Screening Agent

A complete, high-performance **Resume Screening Agent** designed for the **Rooman AI Challenge — 24-Hour AI Agent Challenge** (Junior AI Research Associate selection round).

The agent parses candidate resumes (PDF, DOCX, and plain text), extracts structured fields (name, email, skills, experience, education), and computes a blended relevance score against a given Job Description (JD) using a hybrid approach combining **Large Language Models (Groq Llama 3)** and **NLP TF-IDF Cosine Similarity**.

This project provides both a robust **Command Line Interface (CLI)** and an interactive **Web User Interface (Web UI)** dashboard.

---

## Key Features

1. **Interactive Glassmorphic Web UI**: A modern web dashboard built with HTML, Vanilla CSS, and JavaScript allowing recruiters to edit JDs, adjust weights via an alpha slider, upload resumes in bulk, and review results on an interactive insights panel.
2. **Multi-Format Resume Parsing**: Extracts text from `.pdf` (using `pdfplumber`), `.docx`/`.doc` (using `python-docx`), and `.txt` files.
3. **LLM Structured Extraction**: Automatically extracts structured fields (`name`, `email`, `skills`, `years_of_experience`, `education`) from unstructured resume text using the Groq SDK with JSON-mode schema validation and retry/fallback safety logic.
4. **Hybrid Blended Scoring**: Combines semantic understanding from LLMs with a keyword/token-matching similarity metric (TF-IDF cosine similarity) to compute a robust, non-black-box suitability score.
5. **Offline Demo Mock Mode**: Runs successfully out-of-the-box! If no `GROQ_API_KEY` is provided, the agent automatically falls back to offline evaluations using local mock data and real TF-IDF scoring, allowing direct testing by recruiters with zero setup.
6. **Web Search Acronym Lookup (Optional)**: If a `TAVILY_API_KEY` is supplied, the agent automatically queries Tavily to research unfamiliar tools/technologies on the candidate's resume, enriching the LLM evaluation context.
7. **Tie-Breaking Ranking & Shortlist Export**: Ranks candidates with robust tie-breaking (Final Score -> LLM Score -> Alphabetical) and outputs CSV and JSON lists to `output/`.

---

## Repository Structure

```
resume-screening-agent/
├── README.md               # Project documentation (this file)
├── .env.example            # Environment variables template
├── .gitignore              # Files excluded from Git tracking
├── requirements.txt        # Pinned Python dependencies
├── main.py                 # CLI orchestration entry point
├── app.py                  # FastAPI web server backend
├── resume_parser.py        # Text extraction and LLM parser logic
├── similarity.py           # TF-IDF Cosine Similarity engine
├── scorer.py               # LLM alignment scorer & hybrid blending
├── ranker.py               # Ranking algorithms & CSV/JSON exports
├── watch.py                # Directory watcher for automated screening
├── generate_mock_data.py   # Script to generate job description & 12 mock resumes
├── data/
│   ├── job_description.txt # Job description file used for scoring
│   └── resumes/            # Directory containing test resumes
│       ├── resume_01.pdf
│       └── ...
├── output/
│   ├── ranked_candidates.csv
│   └── ranked_candidates.json
├── docs/
│   ├── scoring_method.md   # Scoring calculations & formulas
│   ├── tradeoffs.md        # Architectural trade-offs & limitations
│   └── sample_run.md       # CLI logs of a sample execution run
└── tests/
    ├── test_parser.py      # Tests for text extraction & parser mock
    ├── test_scorer.py      # Tests for similarity & blending math
    └── test_web.py         # Tests for FastAPI web endpoints
```

---

## Installation & Setup

Ensure you have **Python 3.11+** installed.

1. **Clone/Download the repository** and navigate to the project directory:
   ```bash
   cd resume-screening-agent
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD)**:
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration

1. Copy `.env.example` to create a `.env` file:
   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and populate your keys:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama-3.3-70b-versatile
   TAVILY_API_KEY=your_tavily_api_key_here (optional)
   ```
   *Note: If no `GROQ_API_KEY` is provided, both the CLI and Web App run in **Demo Mock Mode** so you can view an end-to-end run instantly without API keys!*

---

## Usage

### 1. Generating Mock Test Data
If you want to re-generate the default Job Description and the 12 synthetic candidate resumes (in mixed PDF, DOCX, and TXT formats), run:
```bash
python generate_mock_data.py
```

### 2. Running the Interactive Web UI (Recommended)
Launch the FastAPI web application server:
```bash
python app.py
```
Open your browser and navigate to:
👉 **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

**From the Web UI, you can:**
*   Edit the Job Description text in real-time.
*   Drag and drop multiple resume files (`.pdf`, `.docx`, `.txt`) into the dropzone.
*   Slide the **Alpha Slider** to dynamically adjust the balance between **LLM Semantic Scoring** and **TF-IDF Keyword Similarity**.
*   Click **Run Screening Pipeline** to parse, score, and rank candidates.
*   Click on any candidate row in the results table to reveal detailed contact information, education, matched/missing skills, and the LLM's qualitative score justification.

### 3. Running the CLI Pipeline
To execute the screening pipeline via command line arguments, run:
```bash
python main.py --jd data/job_description.txt --resumes data/resumes/ --out output/
```
*   `--jd`: Path to the Job Description file (default: `data/job_description.txt`).
*   `--resumes`: Folder containing candidate resumes (default: `data/resumes/`).
*   `--out`: Target output directory for results (default: `output/`).
*   `--alpha`: Blending weight ratio (default: `0.7`).
*   `--model`: Groq model ID (default: `llama-3.3-70b-versatile`).

### 4. Running the Directory Watcher
You can launch a watcher script that monitors `data/resumes/` in the background. As soon as you drag a new resume file into the directory, it automatically runs the pipeline, stages/commits the changes, and pushes them to GitHub:
```bash
python watch.py
```

---

## Running Automated Tests

To run the unit test suites checking text extraction, blending arithmetic, and mock FastAPI endpoints, use `pytest`:
```bash
python -m pytest
```
All tests should pass.

---

## Core Technologies Used

- **FastAPI / Uvicorn**: High-performance backend router.
- **Jinja2**: HTML rendering template engine.
- **Groq API SDK**: Generates high-speed, structured JSON parsing and screening judgments via Llama 3 models.
- **scikit-learn**: Extracts TF-IDF vectors and computes mathematical cosine-similarity between resumes and job descriptions.
- **pdfplumber**: Performs structured text extraction from PDF files.
- **python-docx**: Read and write Microsoft Word `.docx` documents.
- **reportlab**: Dynamically generates test PDF resumes.
- **pandas**: Used for CLI result table alignment and formatting.
- **pytest**: Test execution framework.
- **tavily-python** (optional): Google/Bing search API wrapper for skill lookups.
