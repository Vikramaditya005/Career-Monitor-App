from agent.skill_config import ROLE_WEIGHTS
def calculate_eligibility(resume_skills, job_skills, role="backend"):
    weights = ROLE_WEIGHTS.get(role, {})
    total_weight = sum(weights.get(skill, 1) for skill in job_skills)
    matched = [skill for skill in job_skills if skill in resume_skills]
    matched_weight = sum(weights.get(skill, 1) for skill in matched)
    if total_weight == 0:
        score = 0
    else:
        score = int((matched_weight / total_weight) * 100)
    missing = [skill for skill in job_skills if skill not in resume_skills]
    return { "eligibility_score": score,"matched_skills": matched,"missing_skills": missing}
