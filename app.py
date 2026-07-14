"""
AI Resume Analyzer
-------------------
A Flask web app that:
1. Accepts a resume (PDF/DOCX) upload and a Job Description (text).
2. Extracts text from the resume.
3. Uses TF-IDF + Cosine Similarity to score the resume against the JD.
4. Extracts skills from both resume & JD and shows matched / missing skills.
5. Gives improvement suggestions.

Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
import os

from resume_analyzer.parser import extract_text_from_file
from resume_analyzer.analyzer import (
    compute_similarity_score,
    extract_skills,
    get_missing_skills,
    generate_suggestions,
)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB max upload

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return jsonify({"error": "No resume file uploaded"}), 400

    resume_file = request.files["resume"]
    job_description = request.form.get("job_description", "").strip()

    if resume_file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    if not job_description:
        return jsonify({"error": "Job description is required"}), 400

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], resume_file.filename)
    resume_file.save(filepath)

    try:
        resume_text = extract_text_from_file(filepath)
    except Exception as e:
        return jsonify({"error": f"Could not read resume: {str(e)}"}), 400
    finally:
        # Clean up uploaded file after reading
        if os.path.exists(filepath):
            os.remove(filepath)

    if not resume_text.strip():
        return jsonify({"error": "Could not extract any text from the resume"}), 400

    # Core analysis
    score = compute_similarity_score(resume_text, job_description)
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)
    matched_skills = sorted(set(resume_skills) & set(jd_skills))
    missing_skills = get_missing_skills(resume_skills, jd_skills)
    suggestions = generate_suggestions(score, missing_skills)

    return jsonify({
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions,
        "resume_skill_count": len(resume_skills),
        "jd_skill_count": len(jd_skills),
    })


if __name__ == "__main__":
    app.run(debug=True)
