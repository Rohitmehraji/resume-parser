# Smart Resume Screening System (AI-Powered)

An AI-powered resume screening API that matches resumes against a job description using Google Gemini for skill extraction and TF-IDF cosine similarity for scoring.

---

## Features

- Parses PDF, DOCX, and TXT resumes
- Extracts technical skills from both JD and resumes using Gemini
- Computes match score (0–100) via TF-IDF + Cosine Similarity
- Returns matched skills, missing skills, and a natural language explanation
- Supports multiple resumes in a single request, ranked by score
- Clean FastAPI with auto-generated `/docs` UI

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI, Uvicorn |
| AI | Google Gemini 1.5 Flash |
| Matching | TF-IDF + Cosine Similarity (scikit-learn) |
| Parsing | pdfplumber, python-docx |
| Config | python-dotenv |

---

## Installation

```bash
git clone https://github.com/yourusername/smart-resume-screening.git
cd smart_resume_screening

pip install -r requirements.txt
```

Copy the environment file and add your Gemini API key:

```bash
cp .env.example .env
# Edit .env and set GEMINI_API_KEY=your_actual_key
```

---

## Run

```bash
uvicorn app.main:app --reload
```

API will be live at: `http://localhost:8000`  
Interactive docs: `http://localhost:8000/docs`

---

## API Example

**Endpoint:** `POST /screen`

**Request:**
```json
{
  "job_description": "Looking for a Python Developer with FastAPI, machine learning, SQL, Docker, and AWS experience. REST API development and model deployment knowledge required.",
  "resume_paths": [
    "resumes/sample_resume.txt",
    "resumes/sample_resume2.txt"
  ]
}
```

**Response:**
```json
{
  "results": [
    {
      "resume_name": "sample_resume.txt",
      "match_score": 84.5,
      "matched_skills": ["Python", "FastAPI", "SQL", "Machine Learning"],
      "missing_skills": ["Docker", "AWS"],
      "explanation": "The candidate demonstrates strong alignment with the role through hands-on experience in Python, FastAPI, and machine learning. Skills like Docker and AWS are not present in the resume but the overall technical profile is competitive for this position."
    },
    {
      "resume_name": "sample_resume2.txt",
      "match_score": 31.2,
      "matched_skills": ["REST APIs", "SQL"],
      "missing_skills": ["Python", "FastAPI", "Machine Learning", "Docker", "AWS"],
      "explanation": "The candidate has limited overlap with the job requirements, matching only on REST APIs and SQL. Core skills like Python, FastAPI, and machine learning are absent, making this profile a weak fit for the role."
    }
  ]
}
```

---

## Approach

### 1. Resume Parsing
Files are parsed based on extension: `pdfplumber` for PDFs, `python-docx` for DOCX, and native file reading for TXT. All outputs are plain text strings passed downstream.

### 2. Skill Extraction using Gemini
Both the JD and each resume text are sent to Gemini 1.5 Flash with a prompt instructing it to return a clean JSON array of technical skills. This handles varied resume formats and extracts implicit skills that keyword matching would miss.

### 3. TF-IDF Matching
The JD and resume texts are vectorized using `TfidfVectorizer` from scikit-learn. Cosine similarity between the two vectors is computed and scaled to a 0–100 score. This captures semantic overlap beyond exact keyword matches.

### 4. Skill Gap Analysis
JD skills and resume skills are compared case-insensitively. Skills present in the JD but absent from the resume surface as missing skills — giving recruiters a quick gap view.

### 5. Explanation Generation
Gemini generates a 2–3 line natural language summary per resume, incorporating the match score, matched skills, and missing skills. A fallback explanation is used if the API call fails.

---

## Project Structure

```
smart_resume_screening/
├── app/
│   ├── main.py           # FastAPI app and /screen endpoint
│   ├── parser.py         # PDF/DOCX/TXT text extraction
│   ├── matcher.py        # TF-IDF scoring and skill comparison
│   ├── gemini_helper.py  # Gemini API calls
│   └── models.py         # Pydantic request/response models
├── resumes/              # Place resume files here
├── requirements.txt
├── .env.example
├── sample_requests.json
└── README.md
```
