import time

import numpy as np
import streamlit as st
from PIL import Image

from src.components.header import header_dashboard
from src.pipelines.face_pipeline import (
    get_face_embeddings,
    predict_attendance,
    train_classifier,
)
from src.pipelines.voice_pipeline import get_voice_embedding
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance , unenroll_student_from_subject
from src.components.dialog_enroll import enroll_dialog
import time
from src.components.subject_card import subject_card, unenroll_button


def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data.get("student_id")

    c1, c2 = st.columns(2, vertical_alignment="center", gap="large")
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"Welcome, {student_data['name']}")
        if student_id is not None:
            st.caption(f"Student ID: {student_id}")

        if st.button(
            "Logout",
            type="secondary",
            key="student_dashboard_logout",
            shortcut="control+backspace",
        ):
            st.session_state["is_logged_in"] = False
            st.session_state.pop("student_data", None)
            st.session_state.pop("user_role", None)
            st.session_state["login_type"] = None
            st.rerun()

    st.space()
    title_col, action_col = st.columns(2)
    with title_col:
        st.header("Your enrolled subjects")
    with action_col:
        if st.button("Enroll in subjects", type="primary", width="stretch"):
            enroll_dialog()

    st.divider()

    with st.spinner("Loading your enrolled subjects..."):
        subjects = get_student_subjects(student_id) or []
        logs = get_student_attendance(student_id) or []

    stats_map = {}
    for log in logs:
        subject_id = log.get("subject_id")
        if subject_id is None:
            continue
        subject_stats = stats_map.setdefault(
            subject_id, {"total": 0, "attended": 0}
        )
        subject_stats["total"] += 1
        if log.get("is_present"):
            subject_stats["attended"] += 1

    if not subjects:
        st.info("You are not enrolled in any subjects yet.")
        return

    cols = st.columns(2)
    for index, subject_row in enumerate(subjects):
        subject = subject_row.get("subjects") or {}
        if isinstance(subject, list):
            subject = subject[0] if subject else {}
        if not subject:
            continue

        subject_id = subject.get("subject_id") or subject_row.get("subject_id")
        stats = stats_map.get(subject_id, {"total": 0, "attended": 0})
        with cols[index % len(cols)]:
            subject_card(
                name=subject.get("name", "Subject"),
                code=subject.get("subject_code", ""),
                section=subject.get("section", ""),
                stats=[
                    ("📅", "Total", stats["total"]),
                    ("✅", "Attended", stats["attended"]),
                ],
                footer_callback=lambda sid=subject_id: unenroll_button(
                    student_id, sid, unenroll_student_from_subject
                ),
            )


def student_screen():
    style_base_layout()
    style_background_dashboard()

    if st.session_state.get("user_role") == "student" and st.session_state.get("student_data"):
        student_dashboard()
        return

    _, content_col, _ = st.columns([1, 3.4, 1], gap="small")
    with content_col:
        brand_col, back_col = st.columns([2.4, 1.4], vertical_alignment="center")
        with brand_col:
            header_dashboard()
        with back_col:
            if st.button(
                "Logout",
                type="secondary",
                key="loginbackbtn",
                shortcut="control+backspace",
                width="stretch",
            ):
                st.session_state["login_type"] = None
                st.rerun()

        st.header("Login using face ID", text_alignment="center")
        show_registration = False
        photo_source = st.camera_input("Position your face in the center")

        if photo_source:
            image = np.array(Image.open(photo_source).convert("RGB"))
            with st.spinner("AI is scanning..."):
                detected, _, num_faces = predict_attendance(image)

            if num_faces == 0:
                st.warning("Face not found.")
            elif num_faces > 1:
                st.warning("Multiple faces detected. Use a photo with one face.")
            elif detected:
                student_id = next(iter(detected))
                students = get_all_students()
                student = next(
                    (item for item in students if item.get("student_id") == student_id),
                    None,
                )
                if student:
                    st.session_state.is_logged_in = True
                    st.session_state.user_role = "student"
                    st.session_state.student_data = student
                    st.toast(f"Welcome back, {student['name']}")
                    st.rerun()
            else:
                st.info("Face not recognized. You can register a new profile.")
                show_registration = True

        if show_registration:
            with st.container(border=True):
                st.subheader("Register a new profile")
                new_name = st.text_input(
                    "Enter your name",
                    placeholder="E.g. Manav Tandel",
                    key="student_registration_name",
                )
                st.caption("Optional: enroll your voice for voice attendance.")
                try:
                    audio_data = st.audio_input(
                        "Record a short phrase, such as ‘I am present’",
                        key="student_voice_enrollment",
                    )
                except Exception:
                    audio_data = None
                    st.warning("Audio recording is unavailable in this browser.")

                if st.button("Create account", type="primary", key="create_student_account"):
                    if not new_name:
                        st.warning("Please enter your name.")
                    else:
                        with st.spinner("Creating profile..."):
                            image = np.array(Image.open(photo_source).convert("RGB"))
                            encodings = get_face_embeddings(image)
                            if encodings:
                                face_embedding = encodings[0].tolist()
                                voice_embedding = (
                                    get_voice_embedding(audio_data.read())
                                    if audio_data is not None
                                    else None
                                )
                                response_data = create_student(
                                    new_name,
                                    face_embedding=face_embedding,
                                    voice_embedding=voice_embedding,
                                )
                                if response_data:
                                    train_classifier()
                                    st.session_state.is_logged_in = True
                                    st.session_state.user_role = "student"
                                    student_record = (
                                        response_data[0]
                                        if isinstance(response_data, list)
                                        else response_data
                                    )
                                    st.session_state.student_data = student_record
                                    st.toast(f"Welcome, {new_name}")
                                    time.sleep(1)
                                    st.rerun()
                            else:
                                st.warning("No face was found. Please retake your photo.")
