import streamlit as st
import database as db
from routine_view import show_plan


def render(uid, history):
    if not history:
        st.info("Your saved routines will appear here.")
    else:
        choices = {h["id"]: f"Plan {h['id']} · {h['created']}" for h in history}
        pid = st.selectbox("Saved routines", list(choices), format_func=choices.get)
        show_plan(db.plan(uid, pid))
        if st.checkbox("Confirm permanent deletion", key=f"del{pid}") and st.button(
            "Delete saved routine"
        ):
            db.remove(uid, pid)
            st.rerun()
