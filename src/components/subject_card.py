import html

import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    safe_name = html.escape(str(name))
    safe_code = html.escape(str(code))
    safe_section = html.escape(str(section))
    card_html = f"""
        <div style="background:white; border-left:8px solid #EB459E; padding:25px;
                    border-radius:20px; border:1px solid black; margin-bottom:20px;">
            <h3 style="margin:0; color:#1e293b; font-size:1.5rem">{safe_name}</h3>
            <p style="color:#64748b; margin:10px 0;">
                Code: <span style="background:#E0E3FF; color:#5865F2;
                padding:2px 8px; border-radius:5px;">{safe_code}</span>
                | Section: {safe_section}
            </p>
    """

    if stats:
        card_html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            card_html += (
                '<div style="background:#EB459E10; padding:5px 12px; '
                'border-radius:12px; font-size:0.9rem">'
                f'{html.escape(str(icon))} <b>{html.escape(str(value))}</b> '
                f'{html.escape(str(label))}</div>'
            )
        card_html += "</div>"

    card_html += "</div>"
    st.markdown(card_html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()


def unenroll_button(student_id, subject_id, unenroll_callback):
    if st.button(
        "Unenroll from this course",
        type="tertiary",
        width="stretch",
        icon=":material/delete_forever:",
        key=f"unenroll_{subject_id}",
    ):
        unenroll_callback(student_id, subject_id)
        st.toast("Unenrolled from the course.")
        st.rerun()
