import streamlit as st
import requests
import base64

# -------------------------------
# 🌟 Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="centered",
)

# -------------------------------
# 🎨 Custom Styling
# -------------------------------
st.markdown("""
    <style>
        .stApp {
            background-color: #0E1117;
            color: white;
            font-family: 'Segoe UI';
        }
        .title {
            text-align: center;
            font-size: 2.5rem;
            color: #00BFFF;
            font-weight: 700;
            margin-bottom: 0.5em;
        }
        .subtitle {
            text-align: center;
            color: #AAAAAA;
            margin-bottom: 2em;
        }
        .result-box {
            background-color: #1E222A;
            padding: 20px;
            border-radius: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# -------------------------------
# 🧠 App Header
# -------------------------------
st.markdown('<div class="title">AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload your resume and paste a job description to see how well you match!</div>', unsafe_allow_html=True)

# -------------------------------
# 📤 File Upload + Input Section
# -------------------------------
resume_file = st.file_uploader("📄 Upload your Resume (PDF only)", type=["pdf"])
job_description = st.text_area("🧾 Paste Job Description Here", height=200)

# Backend API URL
API_URL = "http://127.0.0.1:8000/analyze/"

# -------------------------------
# 🚀 Analyze Button
# -------------------------------
if st.button("🔍 Analyze Resume"):
    if resume_file and job_description.strip():
        with st.spinner("Analyzing resume... Please wait ⏳"):
            files = {'resume': resume_file.getvalue()}
            data = {'job_description': job_description}

            try:
                response = requests.post(API_URL, files={'resume': resume_file}, data=data)
                if response.status_code == 200:
                    result = response.json()

                    st.success("✅ Analysis Complete!")
                    st.markdown("---")
                    st.markdown(f"### 🏆 Final Match Score: **{result['match_score']:.2f}%**")
                    st.progress(result['match_score'] / 100)

                    col1, col2, col3 = st.columns(3)
                    col1.metric("TF-IDF Score", f"{result['tfidf_score']:.2f}%")
                    col2.metric("Skill Match", f"{result['skill_score']:.2f}%")
                    col3.metric("Semantic Similarity", f"{result['semantic_score']:.2f}%")

                    st.markdown("### 🎯 Common Skills Found:")
                    st.markdown(f"`{', '.join(result['common_skills'])}`")

                else:
                    st.error(f"Error: {response.status_code} - {response.text}")

            except Exception as e:
                st.error(f"⚠️ Failed to connect to API: {e}")
    else:
        st.warning("Please upload a resume and enter a job description.")
