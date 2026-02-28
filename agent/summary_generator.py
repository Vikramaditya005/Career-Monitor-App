def generate_candidate_summary(
    matched_skills,
    missing_skills,
    github_strength,
    final_score,
    readiness_level,
    score_trend
):
    strengths = []
    recommendations = []

    if matched_skills:
        strengths.append(
            f"Strong alignment in {', '.join(matched_skills)}."
        )

    if score_trend > 0:
        strengths.append(
            f"Career trajectory improving (+{score_trend} points)."
        )
    elif score_trend < 0:
        recommendations.append(
            "Recent performance decline detected. Review recent contributions."
        )

    if missing_skills:
        for skill in missing_skills:
            recommendations.append(
                f"Build at least one project demonstrating {skill}."
            )

    if github_strength < 60:
        recommendations.append(
            "Increase GitHub activity and push consistent updates."
        )

    summary = (
        f"Overall Assessment: {readiness_level}. "
        f"Final Candidate Score: {final_score}%. "
        + " ".join(strengths)
        + " "
        + "Recommended Actions: "
        + " ".join(recommendations)
    )

    return summary
