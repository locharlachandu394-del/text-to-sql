from io import BytesIO
from pathlib import Path


def format_report(jd_info: dict, resume_info: dict, comparison: dict, questions: list[str]) -> str:
    report = [
        "Resume Screening Report",
        "======================",
        f"Match score: {comparison['match_score']}%",
        f"JD keywords found in resume: {len(comparison['matched_skills'])} of {comparison['jd_skill_count']}",
        "",
        "Matched keywords:",
        ", ".join(comparison['matched_skills']) or "None",
        "",
        "Missing keywords:",
        ", ".join(comparison['missing_skills']) or "None",
        "",
        "Suggested screening questions:",
    ]
    report.extend(f"- {q}" for q in questions)
    return "\n".join(report)


def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def read_pdf(path: str) -> str:
    try:
        import PyPDF2
    except ImportError:
        raise RuntimeError("PDF support requires PyPDF2. Install with `pip install PyPDF2`.")

    text = []
    with open(path, "rb") as fh:
        reader = PyPDF2.PdfReader(fh)
        for page in reader.pages:
            page_text = page.extract_text() or ""
            text.append(page_text)
    return "\n".join(text)


def read_pdf_from_bytes(data: bytes) -> str:
    try:
        import PyPDF2
    except ImportError:
        raise RuntimeError("PDF support requires PyPDF2. Install with `pip install PyPDF2`.")

    text = []
    reader = PyPDF2.PdfReader(BytesIO(data))
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text.append(page_text)
    return "\n".join(text)


def read_docx(path: str) -> str:
    try:
        import docx
    except ImportError:
        raise RuntimeError("DOCX support requires python-docx. Install with `pip install python-docx`.")

    document = docx.Document(path)
    return "\n".join(paragraph.text for paragraph in document.paragraphs)


def read_docx_from_bytes(data: bytes) -> str:
    try:
        import docx
    except ImportError:
        raise RuntimeError("DOCX support requires python-docx. Install with `pip install python-docx`.")

    document = docx.Document(BytesIO(data))
    return "\n".join(paragraph.text for paragraph in document.paragraphs)


def load_text(source: str) -> str:
    path = Path(source)
    if path.exists() and path.is_file():
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            return read_pdf(str(path))
        if suffix == ".docx":
            return read_docx(str(path))
        if suffix in {".txt", ".md", ".csv", ".json", ".yaml", ".yml"} or not suffix:
            try:
                return read_file(str(path))
            except UnicodeDecodeError:
                with open(path, "r", encoding="latin-1") as fh:
                    return fh.read()
        try:
            return read_file(str(path))
        except UnicodeDecodeError:
            with open(path, "r", encoding="latin-1") as fh:
                return fh.read()
    return source


def load_text_from_bytes(data: bytes, filename: str = "") -> str:
    name = filename.lower()
    if name.endswith(".pdf"):
        return read_pdf_from_bytes(data)
    if name.endswith(".docx"):
        return read_docx_from_bytes(data)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")
