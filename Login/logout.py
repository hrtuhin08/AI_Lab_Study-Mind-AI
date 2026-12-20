import streamlit as st
from account_session import switch


def render():
    if st.button("Log out", width="stretch"):
        switch()
