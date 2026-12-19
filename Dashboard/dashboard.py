import streamlit as st
from datetime import timedelta
from modern_ui import table
from smart_priority import ranking


def render(tasks, today, latest, current, refresh):
    st.subheader("Your study overview")
    sessions = (
        [r for r in latest["rows"] if r["Date"] == today.isoformat()] if current else []
    )
    a, b, c, d = st.columns(4)
    a.metric("Subjects", len(set(t["name"] for t in tasks)))
    b.metric(
        "Upcoming exams",
        sum(t["kind"] == "Exam" and t["due"] >= today.isoformat() for t in tasks),
    )
    c.metric("Remaining work", str(sum(t["hours"] for t in tasks)) + " h")
    d.metric("Today's plan", str(len(sessions)) + " h")
    if not tasks:
        st.info(
            "Start in Subjects & deadlines, set your Availability, then open Plan routine."
        )
        if st.button("Try three sample subjects"):
            for name, diff, hours, delta in [
                ("Artificial Intelligence", 5, 6, 5),
                ("Database Systems", 4, 4, 8),
                ("Statistics", 3, 3, 11),
            ]:
                tasks.append(
                    dict(
                        name=name,
                        difficulty=diff,
                        hours=hours,
                        due=(today + timedelta(days=delta)).isoformat(),
                        kind="Exam",
                        topics="",
                    )
                )
            refresh("Sample subjects added. You can edit or remove them.")
    else:
        ranking(tasks, today)
        st.subheader("Today's sessions")
        if sessions:
            table(sessions)
        else:
            st.info(
                "No current sessions for today. Open Plan routine to review your schedule."
            )
        st.caption("Update remaining hours in Subjects & deadlines as you study.")
