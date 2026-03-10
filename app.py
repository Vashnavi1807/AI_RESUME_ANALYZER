import streamlit as st
from resume_parser import extract_text_from_resume
from skills import skills_list
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf","docx"])

job_description = st.text_area("Paste Job Description")

if uploaded_file is not None:

    resume_text = extract_text_from_resume(uploaded_file)

    st.subheader("Resume Text Extracted")
    st.write(resume_text[:1000])

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    st.subheader("Skills Found")
    st.write(found_skills)

    if job_description:

        text = [resume_text, job_description]

        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform(text)

        score = cosine_similarity(vectors)[0][1]

        st.subheader("ATS Match Score")
        st.write(round(score*100,2), "%")