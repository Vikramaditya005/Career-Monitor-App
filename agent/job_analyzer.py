import re
from agent.skill_config import STOPWORDS, COMMON_SKILLS
from agent.resume_analyzer import normalize_skills
def clean_and_tokenize(text: str):
    text=text.lower()
    text=re.sub(r'[^a-z0-9\s]', '', text)
    return text.split()
def extract_skills_from_job(text: str):
    words=clean_and_tokenize(text)
    extracted_skills=[
        word for word in words
        if word not in STOPWORDS and word in COMMON_SKILLS
    ]
    return normalize_skills(extracted_skills)
