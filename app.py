import streamlit as st
import re

# ----- Function to clean text -----
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return text

# ----- Function to score resume -----
def score_resume(jd_text, resume_text):
    jd_clean = clean_text(jd_text)
    resume_clean = clean_text(resume_text)

    # Categories with weights
    weights = {
        "skills": 30,
        "experience": 20,
        "tools": 15,
        "education": 10,
        "soft_skills": 10,
        "formatting": 5,
        "keywords": 5,
        "achievements": 5
    }

    # Keywords to check
    skills_keywords = ["python", "sql", "tableau", "excel", "power bi"]
    tools_keywords = ["aws", "jira", "git"]
    soft_skills_keywords = ["communication", "teamwork", "problem solving", "analytical"]
    education_keywords = ["b.tech", "computer science", "statistics"]
    achievements_keywords = ["reduced", "increased", "improved", "%", "saved"]

    score = 0
    breakdown = {}

    # Skills
    skills_found = sum(1 for s in skills_keywords if s in resume_clean and s in jd_clean)
    skills_score = (skills_found / len(skills_keywords)) * weights["skills"]
    breakdown["Skills"] = round(skills_score, 2)
    score += skills_score

    # Tools
    tools_found = sum(1 for t in tools_keywords if t in resume_clean and t in jd_clean)
    tools_score = (tools_found / len(tools_keywords)) * weights["tools"]
    breakdown["Tools"] = round(tools_score, 2)
    score += tools_score

    # Soft skills
    soft_found = sum(1 for s in soft_skills_keywords if s in resume_clean and s in jd_clean)
    soft_score = (soft_found / len(soft_skills_keywords)) * weights["soft_skills"]
    breakdown["Soft Skills"] = round(soft_score, 2)
    score += soft_score

    # Education
    edu_found = sum(1 for e in education_keywords if e in resume_clean and e in jd_clean)
    edu_score = (edu_found / len(education_keywords)) * weights["education"]
    breakdown["Education"] = round(edu_score, 2)
    score += edu_score

    # Achievements
    ach_found = sum(1 for a in achievements_keywords if a in resume_clean)
    ach_score = (ach_found / len(achievements_keywords)) * weights["achievements"]
    breakdown["Achievements"] = round(ach_score, 2)
    score += ach_score

    # Formatting (simple check if resume has sections like "experience" & "education")
    formatting_score = weights["formatting"] if "experience" in resume_clean and "education" in resume_clean else 0
    breakdown["Formatting"] = round(formatting_score, 2)
    score += formatting_score

    # Keywords (bonus: count overlap of JD & resume)
    jd_words = set(jd_clean.split())
    resume_words = set(resume_clean.split())
    keyword_overlap = len(jd_words.intersection(resume_words))
    keyword_score = min((keyword_overlap / 50) * weights["keywords"], weights["keywords"])
    breakdown["Keywords"] = round(keyword_score, 2)
    score += keyword_score

    return round(score, 2), breakdown

# ----- Streamlit UI -----
st.title("ATS Score Generator")
st.write("Upload a Job Description and Resume to get an ATS Score.")

jd_input = st.text_area("Paste Job Description (JD)")
resume_input = st.text_area("Paste Resume")

if st.button("Analyze"):
    if jd_input and resume_input:
        final_score, details = score_resume(jd_input, resume_input)
        st.subheader(f"Final ATS Score: {final_score}/100")

        st.write("### Breakdown:")
        for category, val in details.items():
            st.write(f"- {category}: {val}")

    else:
        st.warning("Please enter both Job Description and Resume text.")
        

