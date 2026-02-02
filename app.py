import streamlit as st
import tempfile
import json
import os

from loaders import load_file
from matcher import normalize, load_skills, extract_skills, score_match


# ===============================
# Page Config
# ===============================
st.set_page_config(
    page_title="JD–Resume ATS Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Resume vs Job Description – ATS Analyzer")
st.caption(
    "Rule-based, role-specific ATS skill gap analysis"
)


# ===============================
# Sidebar Inputs
# ===============================
with st.sidebar:
    st.header("📄 Inputs")

    resume_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx", "txt"]
    )

    jd_text = st.text_area(
        "Paste Job Description",
        height=300
    )

    run = st.button("🚀 Run Analysis")


# ===============================
# Helper: Render Skill Chips
# ===============================
def render_skills(skills, style="success"):
    for skill in skills:
        if style == "success":
            st.success(skill)
        elif style == "warning":
            st.warning(skill)


# ===============================
# Run Analysis
# ===============================
if run:
    if not resume_file or not jd_text:
        st.error("Please upload a resume AND paste a job description.")
        st.stop()

    with st.spinner("Analyzing resume and job description..."):

        # --- Save resume temporarily ---
        suffix = "." + resume_file.name.split(".")[-1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(resume_file.read())
            resume_path = tmp.name

        # --- Load content ---
        resume_text = load_file(resume_path)
        skills_taxonomy = load_skills()

        resume_words = set(normalize(resume_text))
        jd_words = set(normalize(jd_text))

        # --- Extract skills ---
        resume_skills = extract_skills(resume_words, skills_taxonomy)
        jd_skills = extract_skills(jd_words, skills_taxonomy)

        # --- Score ---
        match_score = score_match(jd_skills, resume_skills)

        matched = sorted(jd_skills & resume_skills)
        missing = sorted(jd_skills - resume_skills)

        os.remove(resume_path)


    # ===============================
    # Results UI
    # ===============================
    st.divider()
    st.subheader("📈 ATS Match Overview")

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        st.metric("Match Score", f"{match_score}%")
        st.progress(match_score / 100)


    # ===============================
    # Skill Breakdown
    # ===============================
    st.divider()
    st.subheader("🧠 Skill Breakdown")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ✅ Matched Skills")
        if matched:
            render_skills(matched, "success")
        else:
            st.info("No matched skills found")

    with col2:
        st.markdown("### ❌ Missing Skills")
        if missing:
            render_skills(missing, "warning")
        else:
            st.success("No missing skills 🎉")


    # ===============================
    # Improvement Suggestions
    # ===============================
    st.divider()
    st.subheader("🚀 Improvement Suggestions")

    if missing and len(missing) > 0:
        st.write(
            "To improve alignment with this job description, consider adding experience with:"
        )
        for skill in missing[:5]:
            st.markdown(f"- **{skill}**")
    else:
        st.success("Your resume is very well aligned with this role.")



    # ===============================
    # Export Report
    # ===============================
    st.divider()
    st.subheader("📦 Export Report")

    report = {
        "score": match_score,
        "matched_skills": matched,
        "missing_skills": missing
    }

    st.download_button(
        label="⬇️ Download JSON Report",
        data=json.dumps(report, indent=2),
        file_name="jd_resume_ats_report.json",
        mime="application/json"
    )

    st.success("Analysis complete ✅")
