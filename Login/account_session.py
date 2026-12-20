import streamlit as st
import uuid


def switch(**state):
    s = st.session_state
    s.clear()
    s.view_id = uuid.uuid4().hex
    s.update(state)
    st.rerun()


def show_code():
    s = st.session_state
    st.success(s.notice)
    st.subheader("Save your recovery code")
    st.code(s.code, language=None)
    st.warning(
        "Copy it somewhere private now. It is shown only once. You need it to reset your password. No email will be sent."
    )
    if st.button("I saved my code · Go to Login", type="primary"):
        switch()
    return
