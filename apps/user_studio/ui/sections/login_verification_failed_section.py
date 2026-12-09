"""
Sign-in verification failed

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the verification failed authentication experience.

Responsibilities:
-----------------
- Explain the authentication outcome
- Provide a clear next action
"""

import streamlit as st

from shared.config.constants import APP_KEY, APP_NAME


def render_section():
    """Render the dedicated verification failed screen."""
    with st.container(key=f"{APP_KEY}-auth-card"):
        st.markdown(
            '<div class="app-auth-overline">'
            "SECURE WORKSPACE ACCESS</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h2 class="app-auth-title">Sign-in verification failed</h2>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="app-auth-description">'
            "verification failed"
            "</p>",
            unsafe_allow_html=True,
        )
        st.info("We could not complete your sign-in. Please return to sign in and request a new link if necessary.")
        if st.button(
            "Return to sign in",
            key=f"{APP_KEY}-verification-failed",
            use_container_width=True,
            type="primary",
        ):
            for key in (
                "auth_error",
                "auth_error_state",
                "auth_notice",
            ):
                st.session_state.pop(key, None)
            st.rerun()
