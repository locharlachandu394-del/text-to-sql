def compare_jd_resume(jd_info: dict, resume_info: dict) -> dict:
    jd_skills = set(jd_info["skills"])
    resume_skills = set(resume_info["skills"])
    matched = sorted(jd_skills & resume_skills)
    missing = sorted(jd_skills - resume_skills)
    score = 0
    if jd_skills:
        score = int(100 * len(matched) / len(jd_skills))
    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "jd_skill_count": len(jd_skills),
        "resume_skill_count": len(resume_skills),
        "match_score": min(score, 100),
    }
