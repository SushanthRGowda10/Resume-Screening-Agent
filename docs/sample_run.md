# Sample Execution Run

The following transcript demonstrates an end-to-end run of the Resume Screening Agent executing in **Demo Mock Mode** on the 12 generated synthetic candidate resumes against the Python Backend / AI Engineer Job Description.

---

## Command Executed

```bash
python main.py
```

---

## Terminal Output & Logs

```
2026-07-17 21:27:36,450 [WARNING] resume_screening_agent: GROQ_API_KEY environment variable is missing or placeholder.
====== RUNNING IN OFFLINE DEMO MOCK MODE ======
Resumes will be parsed and evaluated locally. To run live, set GROQ_API_KEY in your .env file.
2026-07-17 21:27:36,452 [INFO] resume_screening_agent: Loaded Job Description from data\job_description.txt (787 characters)
2026-07-17 21:27:36,453 [INFO] resume_screening_agent: Found 12 resume(s) to process.
2026-07-17 21:27:36,453 [INFO] resume_screening_agent: [1/12] Processing resume_01_alice_dev.pdf...
2026-07-17 21:27:37,798 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:37,798 [INFO] resume_screening_agent: Parsed candidate name: Alice Developer
2026-07-17 21:27:37,801 [INFO] resume_screening_agent: TF-IDF Similarity Score: 28.32/100
2026-07-17 21:27:37,801 [INFO] scorer: Generating local mock LLM evaluation for Alice Developer...
2026-07-17 21:27:37,802 [INFO] resume_screening_agent: LLM Alignment Score: 95/100
2026-07-17 21:27:37,802 [INFO] resume_screening_agent: Blended Final Score: 74.99/100
2026-07-17 21:27:37,802 [INFO] resume_screening_agent: [2/12] Processing resume_02_bob_coder.docx...
2026-07-17 21:27:37,820 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:37,820 [INFO] resume_screening_agent: Parsed candidate name: Bob Coder
2026-07-17 21:27:37,824 [INFO] resume_screening_agent: TF-IDF Similarity Score: 30.94/100
2026-07-17 21:27:37,824 [INFO] scorer: Generating local mock LLM evaluation for Bob Coder...
2026-07-17 21:27:37,824 [INFO] resume_screening_agent: LLM Alignment Score: 90/100
2026-07-17 21:27:37,824 [INFO] resume_screening_agent: Blended Final Score: 72.28/100
2026-07-17 21:27:37,824 [INFO] resume_screening_agent: [3/12] Processing resume_03_carol_analyst.txt...
2026-07-17 21:27:38,246 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,246 [INFO] resume_screening_agent: Parsed candidate name: Carol Analyst
2026-07-17 21:27:38,249 [INFO] resume_screening_agent: TF-IDF Similarity Score: 11.91/100
2026-07-17 21:27:38,249 [INFO] scorer: Generating local mock LLM evaluation for Carol Analyst...
2026-07-17 21:27:38,249 [INFO] resume_screening_agent: LLM Alignment Score: 55/100
2026-07-17 21:27:38,249 [INFO] resume_screening_agent: Blended Final Score: 42.07/100
2026-07-17 21:27:38,249 [INFO] resume_screening_agent: [4/12] Processing resume_04_dave_engineer.pdf...
2026-07-17 21:27:38,276 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,276 [INFO] resume_screening_agent: Parsed candidate name: Dave Engineer
2026-07-17 21:27:38,279 [INFO] resume_screening_agent: TF-IDF Similarity Score: 20.43/100
2026-07-17 21:27:38,279 [INFO] scorer: Generating local mock LLM evaluation for Dave Engineer...
2026-07-17 21:27:38,279 [INFO] resume_screening_agent: LLM Alignment Score: 65/100
2026-07-17 21:27:38,279 [INFO] resume_screening_agent: Blended Final Score: 51.63/100
2026-07-17 21:27:38,279 [INFO] resume_screening_agent: [5/12] Processing resume_05_eve_designer.docx...
2026-07-17 21:27:38,292 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,292 [INFO] resume_screening_agent: Parsed candidate name: Eve Designer
2026-07-17 21:27:38,295 [INFO] resume_screening_agent: TF-IDF Similarity Score: 4.50/100
2026-07-17 21:27:38,295 [INFO] scorer: Generating local mock LLM evaluation for Eve Designer...
2026-07-17 21:27:38,295 [INFO] resume_screening_agent: LLM Alignment Score: 10/100
2026-07-17 21:27:38,295 [INFO] resume_screening_agent: Blended Final Score: 8.35/100
2026-07-17 21:27:38,295 [INFO] resume_screening_agent: [6/12] Processing resume_06_frank_recruiter.txt...
2026-07-17 21:27:38,296 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,296 [INFO] resume_screening_agent: Parsed candidate name: Frank Recruiter
2026-07-17 21:27:38,298 [INFO] resume_screening_agent: TF-IDF Similarity Score: 3.30/100
2026-07-17 21:27:38,299 [INFO] scorer: Generating local mock LLM evaluation for Frank Recruiter...
2026-07-17 21:27:38,299 [INFO] resume_screening_agent: LLM Alignment Score: 5/100
2026-07-17 21:27:38,299 [INFO] resume_screening_agent: Blended Final Score: 4.49/100
2026-07-17 21:27:38,299 [INFO] resume_screening_agent: [7/12] Processing resume_07_grace_ml.pdf...
2026-07-17 21:27:38,325 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,326 [INFO] resume_screening_agent: Parsed candidate name: Grace Machine Learning
2026-07-17 21:27:38,328 [INFO] resume_screening_agent: TF-IDF Similarity Score: 19.54/100
2026-07-17 21:27:38,328 [INFO] scorer: Generating local mock LLM evaluation for Grace Machine Learning...
2026-07-17 21:27:38,329 [INFO] resume_screening_agent: LLM Alignment Score: 98/100
2026-07-17 21:27:38,329 [INFO] resume_screening_agent: Blended Final Score: 74.46/100
2026-07-17 21:27:38,329 [INFO] resume_screening_agent: [8/12] Processing resume_08_hank_frontend.docx...
2026-07-17 21:27:38,342 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,342 [INFO] resume_screening_agent: Parsed candidate name: Hank Frontend
2026-07-17 21:27:38,345 [INFO] resume_screening_agent: TF-IDF Similarity Score: 13.17/100
2026-07-17 21:27:38,345 [INFO] scorer: Generating local mock LLM evaluation for Hank Frontend...
2026-07-17 21:27:38,345 [INFO] resume_screening_agent: LLM Alignment Score: 40/100
2026-07-17 21:27:38,345 [INFO] resume_screening_agent: Blended Final Score: 31.95/100
2026-07-17 21:27:38,345 [INFO] resume_screening_agent: [9/12] Processing resume_09_ivy_accountant.txt...
2026-07-17 21:27:38,345 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,345 [INFO] resume_screening_agent: Parsed candidate name: Ivy Accountant
2026-07-17 21:27:38,348 [INFO] resume_screening_agent: TF-IDF Similarity Score: 3.29/100
2026-07-17 21:27:38,348 [INFO] scorer: Generating local mock LLM evaluation for Ivy Accountant...
2026-07-17 21:27:38,348 [INFO] resume_screening_agent: LLM Alignment Score: 2/100
2026-07-17 21:27:38,348 [INFO] resume_screening_agent: Blended Final Score: 2.39/100
2026-07-17 21:27:38,348 [INFO] resume_screening_agent: [10/12] Processing resume_10_jack_devops.pdf...
2026-07-17 21:27:38,372 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,372 [INFO] resume_screening_agent: Parsed candidate name: Jack DevOps
2026-07-17 21:27:38,376 [INFO] resume_screening_agent: TF-IDF Similarity Score: 8.22/100
2026-07-17 21:27:38,376 [INFO] scorer: Generating local mock LLM evaluation for Jack DevOps...
2026-07-17 21:27:38,376 [INFO] resume_screening_agent: LLM Alignment Score: 70/100
2026-07-17 21:27:38,376 [INFO] resume_screening_agent: Blended Final Score: 51.46/100
2026-07-17 21:27:38,376 [INFO] resume_screening_agent: [11/12] Processing resume_11_karen_backend.docx...
2026-07-17 21:27:38,388 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,388 [INFO] resume_screening_agent: Parsed candidate name: Karen Backend
2026-07-17 21:27:38,392 [INFO] resume_screening_agent: TF-IDF Similarity Score: 28.40/100
2026-07-17 21:27:38,392 [INFO] scorer: Generating local mock LLM evaluation for Karen Backend...
2026-07-17 21:27:38,392 [INFO] resume_screening_agent: LLM Alignment Score: 96/100
2026-07-17 21:27:38,392 [INFO] resume_screening_agent: Blended Final Score: 75.72/100
2026-07-17 21:27:38,392 [INFO] resume_screening_agent: [12/12] Processing resume_12_leo_marketing.txt...
2026-07-17 21:27:38,393 [INFO] resume_parser: Using local mock parser fallback...
2026-07-17 21:27:38,393 [INFO] resume_screening_agent: Parsed candidate name: Leo Marketing
2026-07-17 21:27:38,396 [INFO] resume_screening_agent: TF-IDF Similarity Score: 2.94/100
2026-07-17 21:27:38,396 [INFO] scorer: Generating local mock LLM evaluation for Leo Marketing...
2026-07-17 21:27:38,396 [INFO] resume_screening_agent: LLM Alignment Score: 4/100
2026-07-17 21:27:38,396 [INFO] resume_screening_agent: Blended Final Score: 3.68/100
2026-07-17 21:27:38,396 [INFO] resume_screening_agent: Ranking candidates...
2026-07-17 21:27:38,397 [INFO] ranker: Successfully saved ranked candidates to CSV: output\ranked_candidates.csv
2026-07-17 21:27:38,399 [INFO] ranker: Successfully saved ranked candidates to JSON: output\ranked_candidates.json

===============================================================================================
RANK   | CANDIDATE NAME         | EXP (YRS) | LLM SCORE  | SIM SCORE  | FINAL SCORE
===============================================================================================
1      | Karen Backend          | 8.0       | 96         | 28.4       | 75.72      
2      | Alice Developer        | 6.0       | 95         | 28.3       | 74.99      
3      | Grace Machine Learning | 4.0       | 98         | 19.5       | 74.46      
4      | Bob Coder              | 5.0       | 90         | 30.9       | 72.28      
5      | Dave Engineer          | 7.0       | 65         | 20.4       | 51.63      
6      | Jack DevOps            | 5.0       | 70         | 8.2        | 51.46      
7      | Carol Analyst          | 2.0       | 55         | 11.9       | 42.07      
8      | Hank Frontend          | 3.0       | 40         | 13.2       | 31.95      
9      | Eve Designer           | 3.0       | 10         | 4.5        | 8.35       
10     | Frank Recruiter        | 4.0       | 5          | 3.3        | 4.49       
11     | Leo Marketing          | 2.0       | 4          | 2.9        | 3.68       
12     | Ivy Accountant         | 10.0      | 2          | 3.3        | 2.39       
===============================================================================================

2026-07-17 21:27:38,399 [INFO] resume_screening_agent: Processing complete. Shortlist exported to output/
```

---

## Deliverables Generated

- **CSV Shortlist**: [ranked_candidates.csv](file:///d:/Resume_Screening_Agent/output/ranked_candidates.csv)
- **JSON Shortlist**: [ranked_candidates.json](file:///d:/Resume_Screening_Agent/output/ranked_candidates.json)
