import json
import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_skills(text: str) -> list[str]:
    prompt = f"""Extract all technical skills from the following text.
Return ONLY a valid JSON array of skill strings. No explanation, no markdown, no extra text.

Example output: ["Python", "FastAPI", "SQL", "Docker"]

Text:
{text[:4000]}
"""
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        raw = response.text.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        skills = json.loads(raw.strip())
        return [s.strip() for s in skills if isinstance(s, str)]
    except Exception as e:
        print(f"Gemini skill extraction failed: {e}")
        return []


def generate_explanation(
    matched_skills: list[str],
    missing_skills: list[str],
    match_score: float,
    resume_name: str,
) -> str:
    matched_str = ", ".join(matched_skills[:8]) if matched_skills else "none"
    missing_str = ", ".join(missing_skills[:5]) if missing_skills else "none"

    prompt = f"""Write a 2-3 line professional summary for a resume screening result.
Do not use bullet points. Be concise and direct.

Resume: {resume_name}
Match Score: {match_score:.1f}/100
Matched Skills: {matched_str}
Missing Skills: {missing_str}
"""
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        print(f"Gemini explanation failed: {e}")
        if match_score >= 70:
            return f"The candidate shows strong alignment with the role, demonstrating proficiency in {matched_str}. Skills like {missing_str} are absent but the overall profile is competitive."
        return f"The candidate partially matches the role with skills in {matched_str}. Key gaps include {missing_str}, which may require attention."