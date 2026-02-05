def calculate_eligibility(resume_skills, job_skills):
    resume_skills = resume_skills or []
    job_skills = job_skills or []
    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))
    score = int((len(matched) / len(job_skills)) * 100) if job_skills else 0
    return {"eligibility_score":score,"matched_skills":matched,"missing_skills":missing}   
        
        