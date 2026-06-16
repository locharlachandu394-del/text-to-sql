import argparse
import json

from compare import compare_jd_resume
from parsers import parse_jd, parse_resume
from questions import generate_questions
from report import format_report, load_text


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Resume screening agent: compare job description against resume and generate questions."
    )
    jd_group = parser.add_mutually_exclusive_group(required=True)
    jd_group.add_argument("--jd-file", help="Path to the job description file (any extension)")
    jd_group.add_argument("--jd-text", help="Job description text pasted directly")

    resume_group = parser.add_mutually_exclusive_group(required=True)
    resume_group.add_argument("--resume-file", help="Path to the resume file (any extension)")
    resume_group.add_argument("--resume-text", help="Resume text pasted directly")

    parser.add_argument("--json", action="store_true", help="Output structured JSON instead of plain text")
    args = parser.parse_args()

    jd_text = load_text(args.jd_file) if args.jd_file else args.jd_text
    resume_text = load_text(args.resume_file) if args.resume_file else args.resume_text

    jd_info = parse_jd(jd_text)
    resume_info = parse_resume(resume_text)
    comparison = compare_jd_resume(jd_info, resume_info)
    questions = generate_questions(jd_info, resume_info, comparison)

    if args.json:
        print(json.dumps({
            "job_description": jd_info,
            "resume": resume_info,
            "comparison": comparison,
            "questions": questions,
        }, indent=2))
    else:
        print(format_report(jd_info, resume_info, comparison, questions))


if __name__ == "__main__":
    main()
