"""
analyzer.py
-----------
Core logic for:
1. Resume <-> Job Description similarity scoring (TF-IDF + Cosine Similarity)
2. Skill extraction (keyword-based against a curated skills database)
3. Missing-skill detection
4. Suggestion generation
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from resume_analyzer.skills_db import SKILLS_DATABASE


def clean_text(text: str) -> str:
    """Lowercase and strip extra whitespace/special chars for comparison."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s\+\#\.]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def compute_similarity_score(resume_text: str, job_description: str) -> float:
    """
    Compute a 0-100 similarity score between resume and JD using
    TF-IDF vectorization + cosine similarity.
    """
    documents = [clean_text(resume_text), clean_text(job_description)]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    score = round(similarity * 100, 2)
    return score


def extract_skills(text: str) -> list:
    """
    Match known skills (from SKILLS_DATABASE) that appear in the given text.
    Uses word-boundary regex matching so 'java' doesn't match 'javascript'.
    """
    cleaned = clean_text(text)
    found = []

    for skill in SKILLS_DATABASE:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, cleaned):
            found.append(skill)

    return sorted(set(found))


def get_missing_skills(resume_skills: list, jd_skills: list) -> list:
    """Skills required by the JD but not found in the resume."""
    return sorted(set(jd_skills) - set(resume_skills))


def generate_suggestions(score: float, missing_skills: list) -> list:
    """Generate human-readable improvement suggestions."""
    suggestions = []

    if score < 40:
        suggestions.append(
            "Your resume has low overlap with this job description. "
            "Consider tailoring your summary and experience section to "
            "mirror the language used in the JD."
        )
    elif score < 70:
        suggestions.append(
            "Decent match, but there's room to improve. Add more specific "
            "keywords and quantifiable achievements related to the role."
        )
    else:
        suggestions.append(
            "Strong match! Your resume aligns well with this job description."
        )

    if missing_skills:
        top_missing = ", ".join(missing_skills[:8])
        suggestions.append(
            f"Consider adding or highlighting these skills if you have them: {top_missing}."
        )

    suggestions.append(
        "Use action verbs (built, led, optimized, designed) and quantify "
        "impact wherever possible (e.g., 'reduced load time by 30%')."
    )

    return suggestions
