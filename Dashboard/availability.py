import streamlit as st
from datetime import date

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def render(data, refresh):
    settings = data["settings"]
    st.write(
        "Select one-hour slots in local time. The planner uses the earliest selected slots up to your daily limit."
    )
    with st.form("settings"):
        hours = st.multiselect(
            "Preferred study slots",
            range(24),
            default=settings["hours"],
            format_func=lambda h: f"{h:02}:00 - {h+1:02}:00",
        )
        limit = st.number_input("Maximum hours per day", 1, 24, settings["limit"])
        off = st.multiselect(
            "Weekly days off",
            range(7),
            default=settings["off"],
            format_func=lambda i: days[i],
        )
        blocked = st.text_input(
            "Unavailable dates (YYYY-MM-DD, separated by commas)",
            ", ".join(settings["blocked"]),
        )
        if st.form_submit_button("Save availability", type="primary"):
            try:
                dates = [
                    date.fromisoformat(v.strip()).isoformat()
                    for v in blocked.split(",")
                    if v.strip()
                ]
                if not hours or len(off) == 7:
                    st.error("Choose at least one time slot and one available weekday.")
                else:
                    data["settings"] = dict(
                        hours=sorted(hours), limit=limit, off=off, blocked=dates
                    )
                    refresh("Availability saved.")
            except ValueError:
                st.error("Check the dates. Use YYYY-MM-DD.")
