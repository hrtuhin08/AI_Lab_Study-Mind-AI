import streamlit as st
import database as db
from account_session import switch


def render():
    with st.form("Registration", clear_on_submit=True):
        st.subheader("Registration")
        name = st.text_input("Full name", max_chars=70)
        email = st.text_input("Email", max_chars=254, placeholder="student@example.com")
        password = st.text_input("Password", type="password", max_chars=128)
        confirm = st.text_input("Confirm password", type="password", max_chars=128)
        st.caption(
            "Use at least 8 characters. Save the recovery code on the next screen."
        )
        if st.form_submit_button("Create account", type="primary", width="stretch"):
            try:
                switch(
                    code=db.register(name, email, password, confirm),
                    notice="Account created.",
                )

            except ValueError as exc:
                st.error(str(exc))
