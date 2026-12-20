import streamlit as st
from datetime import date, timedelta
import pandas as pd
from pdf_download import pdf
from csv_download import csv_data


def show_plan(plan):
    rows = plan["rows"]
    first = date.fromisoformat(rows[0]["Date"])
    last = date.fromisoformat(rows[-1]["Date"])
    mode = st.radio("View", ["All sessions", "Week", "Day"], horizontal=True)
    subset = rows
    if mode != "All sessions":
        start = st.date_input(
            "Week starting" if mode == "Week" else "Study date",
            first,
            min_value=first,
            max_value=last,
        )
        end = start + timedelta(days=7 if mode == "Week" else 1)
        subset = [r for r in rows if start.isoformat() <= r["Date"] < end.isoformat()]
    if subset:
        colors = ["#CCF3E6", "#DFEAFF", "#FFEAC9", "#EADFFF", "#FCE1E9"]
        palette = {
            v: colors[i % 5]
            for i, v in enumerate(dict.fromkeys(r["Subject"] for r in rows))
        }
        st.dataframe(
            pd.DataFrame(subset).style.map(
                lambda v: "background-color:" + palette[v], subset=["Subject"]
            ),
            hide_index=True,
            width="stretch",
        )
    else:
        st.info("No study sessions for these dates.")
    st.caption("Downloads include the complete saved routine.")
    a, b = st.columns(2)
    a.download_button(
        "Download CSV", csv_data(rows), "StudyMind.csv", "text/csv", width="stretch"
    )
    b.download_button(
        "Download PDF", pdf(rows), "StudyMind.pdf", "application/pdf", width="stretch"
    )
