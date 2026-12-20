import streamlit as st
import database as db
from account_session import switch


def render():
    with st.form("Login", clear_on_submit=True):
        st.subheader("Login")
        email = st.text_input("Email", max_chars=254, placeholder="student@example.com")
        password = st.text_input("Password", type="password", max_chars=128)
        if st.form_submit_button("Log in", type="primary", width="stretch"):
            try:
                switch(user=db.login(email, password))
            except ValueError as exc:
                st.error(str(exc))
