from fastapi import FastAPI
from agent.schemas import AnalysisRequest, AnalysisResponse
from agent.resume_analyzer import extract_skills_from_resume
from agent.job_analyzer import extract_skills_from_job
from agent.eligibility_engine import calculate_eligibility
from agent.schemas import FullAnalysisRequest, FullAnalysisResponse
from agent.github_analyzer import fetch_user_repos, analyze_repositories
from agent.summary_generator import generate_candidate_summary
from agent.github_agent import router as github_router
from agent.alignment_engine import calculate_github_job_alignment
from agent.trend_tracker import update_user_history
from agent.role_detector import detect_role
app=FastAPI(title="AI Career Monitor")
app.include_router(github_router)
@app.post("/analyze",response_model=AnalysisResponse)
def analyze(data: AnalysisRequest):
    resume_skills=extract_skills_from_resume(data.resume_text)
    job_skills=extract_skills_from_job(data.job_text)
    return calculate_eligibility(resume_skills,job_skills)
@app.post("/full-analysis", response_model=FullAnalysisResponse)
def full_analysis(data: FullAnalysisRequest):
    resume_skills=extract_skills_from_resume(data.resume_text)
    job_skills=extract_skills_from_job(data.job_text)
    detected_role = detect_role(job_skills)
    eligibility_data = calculate_eligibility(resume_skills,job_skills, role=detected_role)
    repos=fetch_user_repos(data.github_username)
    github_data=analyze_repositories(repos)
    github_strength=github_data.get("profile_strength_score",0)
    total_repos=github_data.get("total_repositories",0)
    github_languages = github_data.get("language_distribution", {})
    alignment_score=calculate_github_job_alignment(
    job_skills=job_skills,
    github_languages=github_languages
)
    final_score=int((eligibility_data["eligibility_score"]*0.5)+(github_strength*0.3)+(alignment_score*0.2))
    if final_score >= 80:
        readiness = "Highly Suitable"
    elif final_score >= 60:
        readiness = "Moderately Suitable"
    elif final_score >= 40:
        readiness = "Needs Improvement"
    else:
        readiness = "Not Suitable"
    score_trend = update_user_history(data.github_username,final_score)
    if score_trend > 5:
        trend_status = "Improving"
    elif score_trend < -5:
        trend_status = "Declining"
    else:
        trend_status = "Stable"
    confidence_score = min(100,int( (len(eligibility_data["matched_skills"]) * 10) +(total_repos * 2)))
    summary=generate_candidate_summary(
    matched_skills=eligibility_data["matched_skills"],
    missing_skills=eligibility_data["missing_skills"],
    github_strength=github_strength,
    final_score=final_score,
    readiness_level=readiness,
    score_trend=score_trend
)
    return {
    "eligibility_score":eligibility_data["eligibility_score"],
    "matched_skills":eligibility_data["matched_skills"],
    "missing_skills":eligibility_data["missing_skills"],
    "github_profile_strength":github_strength,
    "github_total_repositories":total_repos,
    "github_job_alignment_score": alignment_score,
    "final_candidate_score":final_score,
    "readiness_level":readiness,
    "summary":summary,
    "score_trend": score_trend,
    "detected_role": detected_role,
    "confidence_score": confidence_score,
    "trend_status": trend_status,
}
