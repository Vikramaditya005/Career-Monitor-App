from fastapi import FastAPI
from agent.schemas import AnalysisRequest, AnalysisResponse
from agent.resume_analyzer import extract_skills_from_resume
from agent.job_analyzer import extract_skills_from_job
from agent.eligibility_engine import calculate_eligibility
app=FastAPI(title="AI Career Monitor")
@app.post("/analyze",response_model=AnalysisResponse)
def analyze(data: AnalysisRequest):
    resume_skills=extract_skills_from_resume(data.resume_text)
    job_skills=extract_skills_from_job(data.job_text)
    return calculate_eligibility(resume_skills,job_skills)