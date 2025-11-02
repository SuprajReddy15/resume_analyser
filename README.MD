# 🤖 AI Resume Analyzer

An intelligent AI tool that compares resumes with job descriptions using NLP and Machine Learning.

### 🚀 Tech Stack
- **Backend:** FastAPI, spaCy, scikit-learn
- **Frontend:** Streamlit
- **Language:** Python 3.10+
- **Deployed on:** Render / HuggingFace Spaces

### ⚙️ Features
- Upload resume (PDF)
- Paste job description
- Get:
  - TF-IDF Similarity
  - Skill Match Score
  - Semantic Similarity
  - Final Resume-to-Job Match Score

### 🧠 Run Locally
```bash
git clone https://github.com/<your-username>/resume_analyser.git
cd resume_analyser
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
streamlit run frontend/app.py
