import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from app.models import ScreenRequest, ScreenResponse, ResumeResult
from app.parser import extract_text
from app.matcher import compute_match_score, compare_skills
from app.gemini_helper import extract_skills, generate_explanation

app = FastAPI(
    title="Smart Resume Screening System",
    description="AI-powered resume screening using Gemini + TF-IDF",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Smart Resume Screening API is running. Visit /docs for usage."}


@app.post("/screen", response_model=ScreenResponse)
def screen_resumes(request: ScreenRequest):
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="Job description cannot be empty.")

    if not request.resume_paths:
        raise HTTPException(status_code=400, detail="At least one resume path is required.")

    jd_text = request.job_description
    jd_skills = extract_skills(jd_text)

    results = []

    for path in request.resume_paths:
        resume_name = os.path.basename(path)

        try:
            resume_text = extract_text(path)
        except FileNotFoundError:
            raise HTTPException(status_code=404, detail=f"Resume not found: {path}")
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

        if not resume_text.strip():
            raise HTTPException(status_code=400, detail=f"Resume appears to be empty: {resume_name}")

        match_score = compute_match_score(jd_text, resume_text)
        resume_skills = extract_skills(resume_text)
        matched_skills, missing_skills = compare_skills(jd_skills, resume_skills)
        explanation = generate_explanation(matched_skills, missing_skills, match_score, resume_name)

        results.append(
            ResumeResult(
                resume_name=resume_name,
                match_score=match_score,
                matched_skills=matched_skills,
                missing_skills=missing_skills,
                explanation=explanation,
            )
        )

    # Sort by match score descending
    results.sort(key=lambda r: r.match_score, reverse=True)

    return ScreenResponse(results=results)
