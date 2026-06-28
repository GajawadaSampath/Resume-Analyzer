import streamlit as st
import os

from parser import parse_pdf
from matcher import match_skills, extract_skills, find_missing_skills
from output import format_output, generate_suggestions, calculate_ats_score

# --- NEW FEATURE START: Modern UI Styling ---
st.set_page_config(
    page_title="Resume Analyzer",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional theme
st.markdown("""
<style>
    .main {
        padding-top: 2rem;
    }
    .hero-title {
        text-align: center;
        font-size: 3rem;
        margin-bottom: 0.5rem;
    }
    .hero-subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .skill-badge {
        display: inline-block;
        background-color: #e3f2fd;
        color: #1976d2;
        padding: 0.25rem 0.75rem;
        margin: 0.25rem;
        border-radius: 15px;
        font-size: 0.9rem;
    }
    .footer {
        text-align: center;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #e0e0e0;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)
# --- NEW FEATURE END ---

# --- NEW FEATURE START: Sidebar ---
with st.sidebar:
    st.header("👨‍💻 Project")
    st.markdown("""
    **Resume Analyzer** is a CPU-First AI tool that analyzes resumes against job descriptions using skill matching algorithms.
    
    ---
    
    ### Instructions
    1. Upload your resume (PDF format)
    2. Enter the job description
    3. View match score and analysis
    4. Get actionable suggestions
    
    ---
    
    ### Supported Formats
    - **PDF** files only
    - Skills: Python, Java, FastAPI, Django, SQL, etc.
    
    ---
    
    ### Team
    - Resume Analyzer Team
    """)
# --- NEW FEATURE END ---

# --- NEW FEATURE START: Hero Section ---
st.markdown('<p class="hero-title">📄 Resume Analyzer</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">Upload your resume and check skill match 🚀</p>', unsafe_allow_html=True)
st.markdown("---")
# --- NEW FEATURE END ---

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"],
    help="Upload your resume in PDF format"
)

job_desc = st.text_area(
    "📝 Enter Job Description",
    height=150,
    placeholder="Paste job description here..."
)

# --- NEW FEATURE START: Check Eligibility Button ---
check_eligible = st.button("🚀 Check Eligibility", type="primary")
# --- NEW FEATURE END ---

# --- NEW FEATURE START: Main Analysis Container ---
if check_eligible:
    # Validation checks
    if uploaded_file is None and not job_desc.strip():
        st.warning("⚠️ Please upload a resume.")
        st.warning("⚠️ Please enter a job description.")
    elif uploaded_file is None:
        st.warning("⚠️ Please upload a resume.")
    elif not job_desc.strip():
        st.warning("⚠️ Please enter a job description.")
    else:
        with st.container():
            os.makedirs("uploads", exist_ok=True)
            file_path = os.path.join("uploads", uploaded_file.name)

            with open(file_path, "wb") as f:
                f.write(uploaded_file.read())

            st.success("✅ File uploaded successfully")

            with st.spinner("⏳ Analyzing Resume..."):
                text = parse_pdf(file_path)

                score, skills = match_skills(text, job_desc)
                result = format_output(score, skills)

                matched_skills_by_category = extract_skills(text)
                missing_skills, missing_by_category = find_missing_skills(text, job_desc)
                ats_score = calculate_ats_score(score, len(text.split()))

            st.success("✅ Resume analyzed successfully!")

            # --- NEW FEATURE START: KPI Metrics Cards ---
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="📊 Match Score",
                    value=f"{result['match_score']}%"
                )
            
            with col2:
                st.metric(
                    label="🎯 ATS Score",
                    value=f"{ats_score}%"
                )
            
            with col3:
                total_found = sum(len(s) for s in matched_skills_by_category.values())
                st.metric(
                    label="✅ Skills Found",
                    value=total_found
                )
            
            with col4:
                st.metric(
                    label="❌ Missing Skills",
                    value=len(missing_skills)
                )
            # --- NEW FEATURE END ---

            # --- NEW FEATURE START: Progress Visualization ---
            st.markdown("### 📈 Score Visualization")
            progress_color = "green" if score > 70 else "orange" if score >= 40 else "red"
            st.progress(score / 100)
            if score < 40:
                st.error(f"🔴 Low Match Score: Focus on adding more relevant skills")
            elif score <= 70:
                st.warning(f"🟠 Medium Match Score: Good potential for improvement")
            else:
                st.success(f"🟢 Strong Match Score: Well aligned with job description")
            # --- NEW FEATURE END ---

            st.markdown("---")

            # --- NEW FEATURE START: Expanders for Detailed Info ---
            with st.expander("📄 View Resume Text", expanded=False):
                st.markdown(f"<div style='padding: 10px;'><small>{text[:1000]}{'...' if len(text) > 1000 else ''}</small></div>", unsafe_allow_html=True)

            with st.expander("✅ Matched Skills by Category", expanded=True):
                if matched_skills_by_category:
                    for category, skills in matched_skills_by_category.items():
                        if skills:
                            st.write(f"**{category.title()}**")
                            badge_html = "".join([f"<span class='skill-badge'>{s.title()}</span>" for s in skills])
                            st.markdown(badge_html, unsafe_allow_html=True)
                            st.write("")
                else:
                    st.write("No skills detected in resume")

            with st.expander("❌ Missing Skills by Category", expanded=True):
                if missing_skills:
                    for category, skills in missing_by_category.items():
                        if skills:
                            st.write(f"**{category.title()}**")
                            badge_html = "".join([f"<span class='skill-badge'>{s.title()}</span>" for s in skills])
                            st.markdown(badge_html, unsafe_allow_html=True)
                            st.write("")
                else:
                    st.success("🎉 No missing skills detected - excellent match!")

            with st.expander("💡 Suggestions for Improvement", expanded=True):
                suggestions = generate_suggestions(missing_skills)
                if suggestions:
                    for suggestion in suggestions:
                        st.markdown(f"- {suggestion}")
                else:
                    st.info("Your resume looks well-optimized for this role!")
            # --- NEW FEATURE END ---
# --- NEW FEATURE END ---

# --- NEW FEATURE START: Footer ---
st.markdown("---")
st.markdown("""
<div class="footer">
    <p><strong>Resume Analyzer</strong></p>
    <p>CPU-First AI Hackathon Project | Built using Python + Streamlit</p>
</div>
""", unsafe_allow_html=True)
# --- NEW FEATURE END ---