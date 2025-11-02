# backend/model.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from backend.utils import nlp, clean_text

# Predefined skill keywords
SKILL_KEYWORDS = [
    "python","flask","django","fastapi","machine learning","deep learning",
    "tensorflow","keras","pytorch","nlp","opencv","sql","mysql","aws",
    "cloud","data structures","html","css","javascript"
]

def tfidf_similarity(text1, text2):
    vec = TfidfVectorizer()
    mat = vec.fit_transform([text1, text2])
    return round(cosine_similarity(mat[0:1], mat[1:2])[0][0] * 100, 2)

def extract_skills(text):
    text = text.lower()
    return list({skill for skill in SKILL_KEYWORDS if skill in text})

def skill_match_score(resume_text, jd_text):
    res_skills = extract_skills(resume_text)
    jd_skills  = extract_skills(jd_text)
    inter = set(res_skills) & set(jd_skills)
    if not jd_skills:
        return 0, res_skills, jd_skills, list(inter)
    score = len(inter) / len(jd_skills) * 100
    return round(score,2), res_skills, jd_skills, list(inter)

def semantic_similarity(text1, text2):
    doc1, doc2 = nlp(text1), nlp(text2)
    return round(doc1.similarity(doc2) * 100, 2)

def compute_final_score(resume_text, job_text):
    """Combines all similarity metrics."""
    resume_clean = clean_text(resume_text)
    job_clean    = clean_text(job_text)

    tfidf_score = tfidf_similarity(resume_clean, job_clean)
    skill_score, res_skills, jd_skills, common_skills = skill_match_score(resume_text, job_text)
    semantic_score = semantic_similarity(resume_text, job_text)

    final_score = round(tfidf_score*0.3 + skill_score*0.4 + semantic_score*0.3, 2)

    return {
        "tfidf_score": tfidf_score,
        "skill_score": skill_score,
        "semantic_score": semantic_score,
        "final_score": final_score,
        "common_skills": common_skills
    }
