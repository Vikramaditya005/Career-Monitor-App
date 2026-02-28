def detect_role(job_skills):
    backend_keywords = {"python", "sql", "fastapi", "django", "flask"}
    frontend_keywords = {"react", "html", "css", "javascript"}
    backend_score = len(set(job_skills) & backend_keywords)
    frontend_score = len(set(job_skills) & frontend_keywords)
    if backend_score > 0 and frontend_score > 0:
        return "fullstack"
    elif backend_score>0:
        return "backend"
    elif frontend_score>0:
        return "frontend"
    else:
        return "backend"
