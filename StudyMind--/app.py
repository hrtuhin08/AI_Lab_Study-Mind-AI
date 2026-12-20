import streamlit as st
import database as db
import json
from datetime import datetime
import modern_ui, logout, profile_page, dashboard, subjects, availability, routine_generator, routine_history
from account_page import auth
from account_session import switch

modern_ui.configure()
db.init_db()
s = st.session_state
now = datetime.now()
today = now.date()

if "user" not in s:
    auth()
    st.stop()
uid, version = s.user
user = db.student(uid, version)
if not user:
    switch()
data = json.loads(user["data"])
tasks = data.setdefault("tasks", [])
settings = data.setdefault(
    "settings", dict(hours=[18, 19, 20], limit=3, off=[], blocked=[])
)
history = db.history(uid)
latest = db.plan(uid, history[0]["id"]) if history else None
current = latest and latest["inputs"] == data


def refresh(message, name=None):
    db.save(uid, name or user["name"], data)
    s.flash = message
    st.rerun()


with st.sidebar:
    st.title("StudyMind AI")
    st.text(user["name"])
    page = st.radio(
        "Workspace",
        key="workspace" + s.view_id,
        options=[
            "Dashboard",
            "Subjects & deadlines",
            "Availability",
            "Plan routine",
            "Routine history",
            "Profile",
        ],
    )
    st.divider()
    logout.render()
    st.caption("CSE 3812 · AI Lab | 40% milestone")
st.caption(today.strftime("%A, %d %B %Y").upper())
st.title(page)
if "flash" in s:
    st.success(s.pop("flash"))
if latest and not current and page in ("Dashboard", "Plan routine"):
    st.warning("Your inputs have changed. Generate a new routine to apply them.")

if page == "Dashboard":
    dashboard.render(tasks, today, latest, current, refresh)
elif page == "Subjects & deadlines":
    subjects.render(tasks, today, refresh)
elif page == "Availability":
    availability.render(data, refresh)
elif page == "Plan routine":
    routine_generator.render(uid, data, now, latest, current)
elif page == "Routine history":
    routine_history.render(uid, history)
else:
    profile_page.render(user, refresh)
