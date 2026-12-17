import streamlit as st

from src.database.db import create_subject


@st.dialog("Create new subject")
def create_subject_dialog(teacher_id):
    st.write("Enter the new subject details.")
    subject_code = st.text_input("Subject ID", placeholder="CS101")
    subject_name = st.text_input("Subject name", placeholder="Computer Science")
    section = st.text_input("Section", placeholder="B")

    if st.button("Create subject", type="primary", width="stretch"):
        if not all((subject_code, subject_name, section)):
            st.warning("Please fill in all fields.")
            return

        try:
            create_subject(subject_code, subject_name, section, teacher_id)
        except Exception as exc:
            st.error(f"Could not create the subject: {exc}")
        else:
            st.toast("Subject created successfully.")
            st.rerun()
