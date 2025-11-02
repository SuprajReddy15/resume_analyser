# backend/main.py
from fastapi import FastAPI, UploadFile, Form
import os
from backend.utils import extract_text_from_pdf
from backend.model import compute_final_score

app = FastAPI(title="AI Resume Analyzer")

# Temporary folder for uploads
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/analyze/")
async def analyze_resume(resume: UploadFile, job_description: str = Form(...)):
    """Analyze resume vs job description and return match score."""
    file_path = os.path.join(UPLOAD_DIR, resume.filename)
    with open(file_path, "wb") as f:
        f.write(await resume.read())

    resume_text = extract_text_from_pdf(file_path)
    result = compute_final_score(resume_text, job_description)

    return {
        "filename": resume.filename,
        "match_score": result["final_score"],
        "tfidf_score": result["tfidf_score"],
        "skill_score": result["skill_score"],
        "semantic_score": result["semantic_score"],
        "common_skills": result["common_skills"]
    }
@app.get("/")
def root():
    return {"message": "AI Resume Analyzer API is running 🚀 — visit /docs or use POST /analyze"}
