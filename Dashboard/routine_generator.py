import streamlit as st
import database as db
from routine_view import show_plan
from csp_solver import solve
from feasibility import display


def render(uid, data, now, latest, current):
    tasks = data["tasks"]
    settings = data["settings"]
    if not tasks:
        st.info("Add a subject or assignment first.")
        st.stop()
    rows, checks = solve(tasks, settings, now)
    display(checks, rows)
    if rows:
        if st.button("Generate & save routine (CSP)", type="primary"):
            db.add_plan(
                uid, now.strftime("%d %b %Y, %H:%M:%S"), dict(inputs=data, rows=rows)
            )
            st.session_state.flash = "Routine saved to your history."
            st.rerun()
    if latest and current:
        st.subheader("Last saved routine")
        show_plan(latest)
