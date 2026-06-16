import re

SKILL_SPLIT_PATTERN = re.compile(r"[\s,;/()\[\]]+")
COMMON_STOP_WORDS = {
    "and", "or", "with", "for", "the", "a", "an", "to", "of", "in", "on", "by", "using",
    "experience", "years", "year", "role", "responsible", "management", "team", "work", "business",
}


def normalize_text(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9\s+\-_.]", " ", text).lower()


def split_terms(text: str) -> list[str]:
    tokens = [token.strip() for token in SKILL_SPLIT_PATTERN.split(text) if token.strip()]
    return [token for token in tokens if token not in COMMON_STOP_WORDS and len(token) > 1]


def extract_sentences(text: str) -> list[str]:
    return [sentence.strip() for sentence in re.split(r"[\.\n]\s*", text) if sentence.strip()]
