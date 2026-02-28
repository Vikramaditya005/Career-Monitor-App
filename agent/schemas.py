from pydantic import BaseModel
from typing import List 
class AnalysisRequest(BaseModel):
    resume_text:str
    job_text:str
class AnalysisResponse(BaseModel):
    eligibility_score:int
    matched_skills:List[str]
    missing_skills:List[str]
class FullAnalysisRequest(BaseModel):
    resume_text: str
    job_text: str
    github_username: str
class FullAnalysisResponse(BaseModel):
    eligibility_score: int
    matched_skills: list[str]
    missing_skills: list[str]
    github_profile_strength: int
    github_total_repositories: int
    final_candidate_score: int
    readiness_level:str
    summary:str
    github_job_alignment_score:int
    score_trend:int
    detected_role:str
    confidence_score:int
    trend_status:str




