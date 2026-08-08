
import streamlit as st

st.title("Job Application Form")

with st.form("job_application_form"):

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")

    education = st.selectbox(
        "Education",
        ["BCA", "B.Tech", "MCA", "M.Tech", "Other"]
    )

    skills = st.text_input("Skills")

    experience = st.number_input(
        "Experience (Years)",
        min_value=0,
        max_value=20
    )

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    apply = st.form_submit_button("Apply for Job")


if apply:

    if name and email and phone:

        st.success("Application Submitted Successfully!")

        st.write("### Your Details")
        st.write("Name:", name)
        st.write("Email:", email)
        st.write("Phone:", phone)
        st.write("Education:", education)
        st.write("Skills:", skills)
        st.write("Experience:", experience, "years")

        if resume:
            st.write("Resume:", resume.name)

    else:
        st.error("Please fill all required details.")
