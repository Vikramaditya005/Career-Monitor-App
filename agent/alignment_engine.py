from agent.skill_config import TECH_LANGUAGE_MAP
def calculate_github_job_alignment(job_skills, github_languages):
    if not github_languages:
        return 0

    github_langs = {lang.lower() for lang in github_languages.keys()}

    matched = 0
    total = 0

    for skill in job_skills:
        total += 1

        # Direct language match
        if skill in github_langs:
            matched += 1
            continue

        # Tech-to-language fallback
        mapped_lang = TECH_LANGUAGE_MAP.get(skill)
        if mapped_lang and mapped_lang in github_langs:
            matched += 1

    if total == 0:
        return 0

    return int((matched / total) * 100)
