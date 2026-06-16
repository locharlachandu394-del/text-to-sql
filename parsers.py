import re
from collections import Counter

from text_utils import normalize_text, split_terms, extract_sentences


def parse_jd(jd_text: str) -> dict:
    text = normalize_text(jd_text)
    sentences = extract_sentences(text)
    keywords = Counter()
    requirements = []

    for sentence in sentences:
        if any(word in sentence for word in ["experience", "skill", "require", "responsible", "must", "should", "preferred", "able", "lead"]):
            requirements.append(sentence)
        for token in split_terms(sentence):
            if token.isdigit() or len(token) <= 2:
                continue
            keywords[token] += 1

    skills = [word for word, _ in keywords.most_common(60)]
    return {
        "raw": jd_text.strip(),
        "skills": skills,
        "requirements": requirements,
    }


def extract_years_of_experience(text: str) -> int:
    matches = re.findall(r"(\d+)\s*(?:\+|\b)\s*years", text.lower())
    if matches:
        return max(int(value) for value in matches)
    matches = re.findall(r"(\d+)\s*(?:\+|\b)\s*yrs", text.lower())
    if matches:
        return max(int(value) for value in matches)
    return 0


def parse_resume(resume_text: str) -> dict:
    keywords = Counter()
    sections = {
        "skills": [],
        "experience": [],
        "education": [],
        "summary": [],
    }
    current_section = None

    for line in resume_text.splitlines():
        lowered = line.strip().lower()
        if not lowered:
            continue

        if any(marker in lowered for marker in ["skills", "technical skills", "expertise", "competencies"]):
            current_section = "skills"
        elif any(marker in lowered for marker in ["experience", "work history", "professional experience"]):
            current_section = "experience"
        elif any(marker in lowered for marker in ["education", "academic", "certification"]):
            current_section = "education"
        elif any(marker in lowered for marker in ["summary", "profile", "about"]):
            current_section = "summary"

        if current_section:
            sections[current_section].append(line.strip())

        for token in split_terms(line.lower()):
            keywords[token] += 1

    skills = [token for token, _ in keywords.most_common(80)]
    years = extract_years_of_experience(resume_text)
    return {
        "raw": resume_text.strip(),
        "skills": skills,
        "sections": sections,
        "years_experience": years,
    }
