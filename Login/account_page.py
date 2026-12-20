import streamlit as st
import login, registration, forgot_password
from account_session import show_code


def auth():
    s = st.session_state
    st.markdown(
        """<div class="hero"><div class="tag">CSE 3812 &nbsp; / &nbsp; AI LAB</div>
    <h1>StudyMind AI</h1>Intelligent Adaptive Study Planner</div>""",
        unsafe_allow_html=True,
    )
    left, right = st.columns([1, 1.2], gap="large")
    with left:
        st.header("Plan your study week")
        st.write("Build a personal routine around your deadlines and free hours.")
        st.markdown(
            "**01　Set your priorities**\n\nList your subjects, difficulty and remaining work.\n\n"
            "**02　Check your time**\n\nSpot a shortage before an exam or assignment.\n\n"
            "**03　Save your routine**\n\nKeep earlier plans and export your schedule."
        )
    with right:
        if "code" in s:
            return show_code()
        mode = st.radio(
            "Account",
            key="auth" + s.get("view_id", ""),
            options=["Login", "Registration", "Forgot Password"],
            horizontal=True,
            label_visibility="collapsed",
        )
        pages = {
            "Login": login,
            "Registration": registration,
            "Forgot Password": forgot_password,
        }
        pages[mode].render()
