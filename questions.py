from typing import List


def derive_question_from_requirement(requirement: str) -> str:
    requirement = requirement.strip().rstrip('.')
    if "lead" in requirement or "manage" in requirement:
        return f"Tell me about a time when you led a team or managed a project that is similar to this requirement: '{requirement}'."
    if "design" in requirement or "architect" in requirement:
        return f"How have you designed or architected solutions that match this job requirement: '{requirement}'?"
    if "communicate" in requirement or "stakeholder" in requirement or "present" in requirement:
        return f"Describe a situation where you communicated results or worked with stakeholders in line with: '{requirement}'."
    return f"How do you satisfy this requirement from the JD: '{requirement}'?"


def generate_questions(jd_info: dict, resume_info: dict, comparison: dict) -> List[str]:
    questions: list[str] = []
    if comparison["match_score"] < 50:
        questions.append(
            "Based on the JD, what experience do you have that best matches the core responsibilities of this role?"
        )

    for skill in comparison["matched_skills"][:8]:
        questions.append(f"Can you describe a project where you used {skill} and how it contributed to the results?")

    for skill in comparison["missing_skills"][:6]:
        questions.append(
            f"Do you have any hands-on experience with {skill}? If not, how would you approach learning and applying it in this role?"
        )

    if resume_info["years_experience"]:
        questions.append(
            f"Your resume mentions {resume_info['years_experience']} years of experience. Can you tell me about your most relevant accomplishment during that time?"
        )
    else:
        questions.append(
            "How many years of professional experience do you have in roles similar to this JD?"
        )

    for req in jd_info["requirements"][:4]:
        questions.append(derive_question_from_requirement(req))

    unique: list[str] = []
    for q in questions:
        if q not in unique:
            unique.append(q)
    return unique[:12]
