COMMON_SKILLS=["python","java","c","c++","html","css","sql","machine learning","react","docker","git","fastapi"]
def extract_skills_from_resume(text: str):
    text=text.lower()
    return[skill for skill in COMMON_SKILLS if skill in text]