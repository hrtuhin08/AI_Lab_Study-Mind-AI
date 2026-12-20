from datetime import date, timedelta
import streamlit as st
from modern_ui import table


def priority(task, today):
    days = max(1, (date.fromisoformat(task["due"]) - today).days)
    return round(
        40 / days + 6 * task["difficulty"] + min(30, 10 * task["hours"] / days), 1
    )


def ranking(tasks, today):
    ranked = sorted(tasks, key=lambda t: -priority(t, today))
    st.subheader("Priority ranking")
    st.caption(
        "Higher scores reflect closer deadlines, greater difficulty and more hours left per day. Scheduling respects deadlines first."
    )
    table(
        [
            {
                "Subject": t["name"],
                "Type": t["kind"],
                "Due": t["due"],
                "Days left": (date.fromisoformat(t["due"]) - today).days,
                "Priority": (
                    "High"
                    if priority(t, today) >= 45
                    else "Medium" if priority(t, today) >= 25 else "Low"
                ),
                "Score": priority(t, today),
            }
            for t in ranked
        ]
    )
