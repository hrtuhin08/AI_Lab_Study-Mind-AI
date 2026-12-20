import streamlit as st
from modern_ui import table


def check_deadline(checks, task, needed, slots):
    if checks and checks[-1]["Before"] == task["due"]:
        checks.pop()
    checks.append(
        {
            "Before": task["due"],
            "Required (h)": needed,
            "Available (h)": len(slots),
            "Shortfall (h)": max(0, needed - len(slots)),
        }
    )


def display(checks, rows):
    st.subheader("Feasibility check")
    st.caption(
        "Cumulative hours before each deadline. Sessions start on the hour and exclude the deadline day."
    )
    table(checks)
    if rows:
        st.success(f"All {len(rows)} hours fit before their deadlines.")
    else:
        gap = next(c for c in checks if c["Shortfall (h)"])
        st.error(
            f"Short by {gap['Shortfall (h)']} h before {gap['Before']}. Add earlier time slots or revise the workload. Update any expired deadlines."
        )
