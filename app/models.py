from pydantic import BaseModel
from typing import List


class ScreenRequest(BaseModel):
    job_description: str
    resume_paths: List[str]


class ResumeResult(BaseModel):
    resume_name: str
    match_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    explanation: str


class ScreenResponse(BaseModel):
    results: List[ResumeResult]
