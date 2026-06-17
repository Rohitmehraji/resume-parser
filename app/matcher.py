from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_match_score(jd_text: str, resume_text: str) -> float:
    if not jd_text.strip() or not resume_text.strip():
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([jd_text, resume_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(float(score) * 100, 2)


def compare_skills(jd_skills: list[str], resume_skills: list[str]) -> tuple[list[str], list[str]]:
    jd_lower = {s.lower(): s for s in jd_skills}
    resume_lower = {s.lower() for s in resume_skills}

    matched = [original for key, original in jd_lower.items() if key in resume_lower]
    missing = [original for key, original in jd_lower.items() if key not in resume_lower]

    return matched, missing
