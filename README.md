# 🤖 AI Resume Analyzer

An AI-powered web application that analyzes how well a resume matches a given
job description. It extracts text from the resume (PDF/DOCX/TXT), compares it
against the job description using **TF-IDF vectorization + Cosine Similarity**,
and highlights **matched skills**, **missing skills**, and gives actionable
**improvement suggestions**.

## ✨ Features

- 📄 Upload resume in **PDF, DOCX, or TXT** format
- 📝 Paste any Job Description (JD)
- 📊 Get a **match score (0–100%)** using NLP-based text similarity
- ✅ See which skills from the JD are **present** in your resume
- ⚠️ See which important skills are **missing**
- 💡 Get personalized suggestions to improve your resume
- 🌐 Clean, responsive web UI (Flask + vanilla JS)

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **NLP/ML:** scikit-learn (TF-IDF Vectorizer, Cosine Similarity)
- **File Parsing:** pdfplumber (PDF), python-docx (DOCX)
- **Frontend:** HTML, CSS, JavaScript (no framework needed)

## 📂 Project Structure

```
ai-resume-analyzer/
├── app.py                     # Flask app & routes
├── requirements.txt            # Python dependencies
├── resume_analyzer/
│   ├── __init__.py
│   ├── parser.py               # Extracts text from PDF/DOCX/TXT
│   ├── analyzer.py             # TF-IDF similarity + skill extraction
│   └── skills_db.py            # Curated skills keyword database
├── templates/
│   └── index.html              # Main web page
├── static/
│   ├── style.css               # Styling
│   └── script.js                # Frontend logic (fetch API calls)
└── sample_data/
    └── sample_job_description.txt
```

## 🚀 How to Run

1. **Clone / extract the project**
   ```bash
   cd ai-resume-analyzer
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   python app.py
   ```

5. Open your browser at **http://127.0.0.1:5000**

## 📈 How the Matching Works

1. The resume and job description are cleaned (lowercased, special
   characters removed).
2. Both texts are converted into TF-IDF vectors — this represents how
   important each word is relative to the two documents.
3. **Cosine similarity** is computed between the two vectors to get a
   score between 0–100%, indicating textual/contextual overlap.
4. Separately, a curated **skills database** (`skills_db.py`) is used to
   extract known technical/soft skills mentioned in each document via
   regex keyword matching.
5. The app computes the intersection (matched skills) and difference
   (missing skills) between resume skills and JD skills.

## 🔮 Possible Future Enhancements

- Use sentence embeddings (e.g., `sentence-transformers`) for deeper
  semantic matching instead of pure keyword-based TF-IDF.
- Add resume formatting/ATS-friendliness checks (fonts, sections, length).
- Support multiple resume comparisons against one JD (batch mode).
- Add a database to store analysis history per user.
- Deploy on Render/Railway/AWS with a public link for the resume/portfolio.

## 📝 For Your Resume / Portfolio

You can describe this project as:

> **AI Resume Analyzer** — Built a full-stack web app using Flask and
> scikit-learn that parses resumes (PDF/DOCX) and computes a match score
> against job descriptions using TF-IDF and cosine similarity, along with
> automated skill-gap detection across 100+ technical and soft skills.

## 📄 License

Free to use and modify for learning, personal projects, and resumes.
