import streamlit as st
import os

from parser import parse_pdf
from matcher import match_skills
from output import format_output

st.set_page_config(page_title="Resume Analyzer", layout="centered")

st.title("📄 Resume Analyzer")
st.write("Upload your resume and check skill match 🚀")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_desc = st.text_area(
    "Enter Job Description",
    "python sql api fastapi backend developer"
)

if uploaded_file is not None:
    os.makedirs("uploads", exist_ok=True)
    file_path = os.path.join("uploads", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully ✅")

    text = parse_pdf(file_path)

    score, skills = match_skills(text, job_desc)
    result = format_output(score, skills)

    st.subheader("📊 Results")
    st.write(f"**Match Score:** {result['match_score']}%")
    st.write("**Matched Skills:**")
    st.write(result["matched_skills"])
    