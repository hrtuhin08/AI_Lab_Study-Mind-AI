import streamlit as st
import pandas as pd


def configure():
    st.set_page_config(page_title="StudyMind AI", page_icon="📘", layout="wide")
    st.markdown(
        """<style>
    .block-container{max-width:1160px;padding-top:3.8rem}
    [data-testid=stMetric]{background:white;border:1px solid #d9e5ea;padding:16px;border-radius:14px}
    [data-testid=stForm]{background:white;border-radius:16px;padding:24px}
    [data-testid=stMetricValue]{color:#116b61}
    .hero{padding:32px;border-radius:20px;background:linear-gradient(125deg,#112e48,#125c60);color:white;margin-bottom:20px}
    .hero h1{color:white;font-size:2.4rem;letter-spacing:-1px}
    .tag{color:#8ce5ca;font-size:12px;font-weight:bold;letter-spacing:2px}
    </style>""",
        unsafe_allow_html=True,
    )


def table(rows):
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
