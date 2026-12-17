import streamlit as st

from src.components.header import header_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_screen():
    style_base_layout()
    style_background_home()
    st.markdown('<span class="home-screen-marker"></span>', unsafe_allow_html=True)

    header_home()

    student_col, teacher_col = st.columns(2, gap="large", vertical_alignment="center")

    with student_col:
        st.header("I'm Student", text_alignment="center")
        st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=112)
        if st.button(
            "Student Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right",
            width="content",
        ):
            st.session_state["login_type"] = "student"
            st.rerun()

    with teacher_col:
        st.header("I'm Teacher", text_alignment="center")
        st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=128)
        if st.button(
            "Teacher Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right",
            width="content",
        ):
            st.session_state["login_type"] = "teacher"
            st.rerun()
