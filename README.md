# 📊 JD–Resume ATS Analyzer

A simple, rule-based **ATS alignment analyzer** built using **Python and Streamlit**.  
It compares a resume against a job description and highlights **skill match percentage, matched skills, and missing skills**.

This project is intentionally designed to be **explainable and deterministic**, similar to how real Applicant Tracking Systems work.

---
## 🎯 Current Scope

- Targeted for **DevOps / Cloud / Platform Engineer** roles
- Uses a DevOps-focused skill taxonomy (Docker, Kubernetes, CI/CD, IaC, Cloud)
- Job Description scoring is optimized for DevOps-related keywords

---

## 🎯 Purpose

Many resumes fail ATS screening due to **missing or mismatched keywords**, even when candidates are qualified.

This tool helps:
- Understand ATS-style resume screening
- Identify missing skills for a specific job description
- Improve resume targeting before applying

---

## ✨ Features

- Upload resume (PDF / DOCX / TXT)
- Paste job description as text
- Skill extraction using predefined taxonomy
- ATS-style match score calculation
- Clear list of matched and missing skills
- Improvement suggestions
- Export results as JSON and PDF
- Clean Streamlit-based UI

---

## 🛠 Tech Stack

- Python
- Streamlit (UI)
- PyPDF2, python-docx (resume parsing)
- YAML (skill taxonomy)
- ReportLab (PDF export)

---

## 📁 Project Structure
jd_resume_analyser/
- ├── app.py # Streamlit application
- ├── loaders.py # Resume file loaders
- ├── matcher.py # Skill extraction & scoring logic
- ├── data/
- │ └── devops_skills.yaml
- ├── requirements.txt
- ├── README.md
- └── .gitignore

## ⚙️ How It Works

1. Resume text is extracted from the uploaded file
2. Job description text is normalized
3. Both texts are matched against a skill taxonomy
4. ATS score is calculated using:

### (matched JD skills / total JD skills) × 100

5. Missing skills are shown as improvement suggestions

---


## 🚧 Future Enhancements

- Weighted skill scoring
- Role-specific taxonomies
- Resume keyword density insights
- GitHub Actions automation
- Multi-role support (SRE, Platform, Cloud) 
