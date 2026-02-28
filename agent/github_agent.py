from fastapi import APIRouter
from agent.github_analyzer import fetch_user_repos, analyze_repositories
router = APIRouter()
@router.get("/github/{username}")
def analyze_github(username: str):
    repos=fetch_user_repos(username)
    analysis=analyze_repositories(repos)
    return analysis