import requests
GITHUB_API_BASE="https://api.github.com"
def fetch_user_repos(username):
    url=f"{GITHUB_API_BASE}/users/{username}/repos"
    response=requests.get(url)
    if response.status_code!=200:
        return[]
    return response.json()
from datetime import datetime, timedelta
def analyze_repositories(repos):
    total_repos=0
    total_stars=0
    languages={}
    recent_active_repos=0
    thirty_days_ago=datetime.utcnow()- timedelta(days=30)
    for repo in repos:
        if repo.get("fork"):
            continue
        total_repos+=1
        total_stars+=repo.get("stargazers_count", 0)
        lang=repo.get("language")
        if lang:
            languages[lang.lower()]=languages.get(lang.lower(),0)+1
        pushed_at=repo.get("pushed_at")
        if pushed_at:
            try:
                pushed_date=datetime.strptime(
                    pushed_at,"%Y-%m-%dT%H:%M:%SZ"
                )
                if pushed_date>=thirty_days_ago:
                    recent_active_repos+=1
            except Exception:
                pass
    language_diversity=len(languages)
    repo_score=min(total_repos*4,40)
    reputation_score=min(total_stars*2,30)
    activity_score=min(recent_active_repos*10,30)
    profile_strength_score=repo_score+reputation_score+activity_score
    return {"total_repositories": total_repos,"total_stars": total_stars,"language_distribution": languages,"recent_active_repositories": recent_active_repos,"profile_strength_score": profile_strength_score}
