# backend/utils.py
import PyPDF2
import re
import spacy

# Load NLP model globally (only once)
nlp = spacy.load("en_core_web_md")

def extract_text_from_pdf(pdf_path: str) -> str:
    """Reads text from a PDF file."""
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def clean_text(text: str) -> str:
    """Cleans text for TF-IDF comparison."""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    doc = nlp(text)
    tokens = [token.lemma_ for token in doc if not token.is_stop and len(token) > 2]
    return " ".join(tokens)
