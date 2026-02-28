import re
from agent.skill_config import SKILL_ALIASES, STOPWORDS, COMMON_SKILLS
def clean_and_tokenize(text: str):
    text=text.lower()
    text=re.sub(r'[^a-z0-9\s]', '',text)
    return text.split()
def normalize_skills(skills):
    normalized=[]
    for skill in skills:
        if skill in SKILL_ALIASES:
            normalized.append(SKILL_ALIASES[skill])
        else:
            normalized.append(skill)
    return list(set(normalized))
def extract_skills_from_resume(text: str):
    words=clean_and_tokenize(text)
    extracted_skills=[
        word for word in words
        if word not in STOPWORDS and word in COMMON_SKILLS
    ]
    return normalize_skills(extracted_skills)
