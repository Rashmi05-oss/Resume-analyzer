import streamlit as st
import PyPDF2

roles = {

    "Data Analyst": ["python", "sql", "excel", "power bi", "tableau", "data analysis"],
    "Software Engineer": ["java", "python", "c++", "data structures", "algorithms", "oops"],
}


def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text.lower()

st.title("Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)
    st.write(text[:1000])

    for role, skills in roles.items():
        found = []
        for skill in skills:
            if skill.lower() in text:
                found.append(skill)
        score = int((len(found)/len(skills))*100)

        st.write(f"{role} Score: {score}")
        st.write("Skills:", found)