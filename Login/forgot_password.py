import streamlit as st
import database as db
from account_session import switch


def render():
    with st.form("Forgot Password", clear_on_submit=True):
        st.subheader("Forgot Password")
        email = st.text_input("Email", max_chars=254, placeholder="student@example.com")
        st.caption(
            "Use the recovery code you saved when registering or last resetting your password."
        )
        recovery = st.text_input("Recovery code", type="password", max_chars=40)
        password = st.text_input("New password", type="password", max_chars=128)
        confirm = st.text_input("Confirm password", type="password", max_chars=128)
        st.caption(
            "Use at least 8 characters. Save the recovery code on the next screen."
        )
        if st.form_submit_button("Reset password", type="primary", width="stretch"):
            try:
                switch(
                    code=db.reset(email, recovery, password, confirm),
                    notice="Password updated. Your old code has expired.",
                )

            except ValueError as exc:
                st.error(str(exc))
