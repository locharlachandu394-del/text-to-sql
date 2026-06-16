import streamlit as st
from compare import compare_jd_resume
from parsers import parse_jd, parse_resume
from questions import generate_questions
from report import format_report, load_text_from_bytes

st.set_page_config(
    page_title="Resume Screening Dashboard",
    page_icon="🎯",
    layout="wide",
)

st.markdown(
    """
    <style>
    .reportview-container {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #1f2937 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #1f2937 100%);
        color: #f0f9ff;
    }
    
    .stMetric {
        background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%);
        padding: 20px;
        border-radius: 12px;
        border: 2px solid #3b82f6;
        box-shadow: 0 8px 16px rgba(59, 130, 246, 0.3);
    }
    
    .stMetric > div > label {
        color: #e0e7ff;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stMetric > div > div {
        font-size: 36px;
        color: #fbbf24;
        font-weight: 700;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        font-size: 16px;
        font-weight: 700;
        padding: 12px 32px;
        border: none;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        box-shadow: 0 6px 16px rgba(16, 185, 129, 0.6);
        transform: translateY(-2px);
    }
    
    .stTextInput > div > div > input, 
    .stTextArea > div > div > textarea {
        background-color: #1f2937;
        color: #f0f9ff;
        border: 2px solid #3b82f6;
        border-radius: 8px;
        font-size: 14px;
    }
    
    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: #9ca3af;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #fbbf24;
        box-shadow: 0 0 8px rgba(251, 191, 36, 0.5);
    }
    
    h1 {
        color: #fbbf24;
        font-size: 48px;
        font-weight: 800;
        text-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
        margin-bottom: 16px;
    }
    
    h3 {
        color: #60a5fa;
        font-size: 24px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 24px;
        margin-bottom: 16px;
    }
    
    p {
        color: #d1d5db;
        font-size: 15px;
        line-height: 1.6;
    }
    
    .stExpander {
        background-color: #1f2937;
        border: 2px solid #3b82f6;
        border-radius: 8px;
    }
    
    .stExpander > div > div {
        color: #e0e7ff;
    }
    
    .stExpander > button {
        color: #60a5fa;
        font-weight: 600;
    }
    
    .stExpander > button:hover {
        background-color: rgba(96, 165, 250, 0.1);
    }
    
    .stFileUploader {
        background-color: #1f2937;
        border: 2px dashed #3b82f6;
        border-radius: 8px;
        padding: 16px;
    }
    
    .stFileUploader > div > div > label {
        color: #60a5fa;
        font-weight: 600;
    }
    
    strong {
        color: #fbbf24;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎯 Resume Screening Dashboard")
st.write(
    "Upload or paste a job description and a resume, then generate a skill match score and relevant screening questions."
)

with st.expander("How to use", expanded=True):
    st.markdown(
        """
        - Upload PDF, DOCX, TXT or other text files.
        - Or paste JD and resume text directly.
        - Click Analyze to generate the match report and questions.
        """
    )

col1, col2 = st.columns(2)
with col1:
    st.subheader("Job Description")
    jd_file = st.file_uploader(
        "Upload JD file",
        type=["txt", "md", "pdf", "docx", "json", "yaml", "yml", "csv"],
        key="jd_file",
    )
    jd_text = st.text_area("Or paste JD text", height=220)

with col2:
    st.subheader("Resume")
    resume_file = st.file_uploader(
        "Upload resume file",
        type=["txt", "md", "pdf", "docx", "json", "yaml", "yml", "csv"],
        key="resume_file",
    )
    resume_text = st.text_area("Or paste resume text", height=220)

analyze = st.button("Analyze")

jd_source = None
resume_source = None

if jd_file is not None:
    try:
        jd_source = load_text_from_bytes(jd_file.read(), jd_file.name)
    except Exception as exc:
        st.error(f"Unable to read JD file: {exc}")
elif jd_text.strip():
    jd_source = jd_text.strip()

if resume_file is not None:
    try:
        resume_source = load_text_from_bytes(resume_file.read(), resume_file.name)
    except Exception as exc:
        st.error(f"Unable to read resume file: {exc}")
elif resume_text.strip():
    resume_source = resume_text.strip()

if analyze:
    if not jd_source or not resume_source:
        st.warning("Please provide both job description and resume text before analyzing.")
    else:
        jd_info = parse_jd(jd_source)
        resume_info = parse_resume(resume_source)
        comparison = compare_jd_resume(jd_info, resume_info)
        questions = generate_questions(jd_info, resume_info, comparison)

        st.markdown("---")
        mcol1, mcol2, mcol3 = st.columns(3)
        mcol1.metric("Match score", f"{comparison['match_score']}%")
        mcol2.metric("JD keywords", comparison["jd_skill_count"])
        mcol3.metric("Resume keywords", comparison["resume_skill_count"])

        st.markdown("### Match details")
        with st.expander("Matched keywords", expanded=True):
            st.write(", ".join(comparison["matched_skills"]) or "None")

        with st.expander("Missing JD keywords", expanded=False):
            st.write(", ".join(comparison["missing_skills"]) or "None")

        st.markdown("### Suggested screening questions")
        for idx, question in enumerate(questions, start=1):
            st.write(f"**{idx}.** {question}")

        st.markdown("---")
        with st.expander("Full report text", expanded=False):
            st.code(format_report(jd_info, resume_info, comparison, questions))
