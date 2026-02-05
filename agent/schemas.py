from pydantic import BaseModel
from typing import List 
class AnalysisRequest(BaseModel):
    resume_text:str
    job_text:str
class AnalysisResponse(BaseModel):
    eligibility_score:int
    matched_skills:List[str]
    missing_skills:List[str]
