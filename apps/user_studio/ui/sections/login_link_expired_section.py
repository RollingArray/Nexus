"""
Sign-in link expired

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the expired authentication experience.

Responsibilities:
-----------------
- Explain the authentication outcome
- Provide a clear next action
"""

import streamlit as st

from shared.config.constants import APP_KEY, APP_NAME


def render_section():
    """Render the dedicated expired screen."""
    with st.container(key=f"{APP_KEY}-auth-card"):
        st.markdown(
            '<div class="app-auth-overline">'
            "SECURE WORKSPACE ACCESS</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h2 class="app-auth-title">Sign-in link expired</h2>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="app-auth-description">'
            "expired"
            "</p>",
            unsafe_allow_html=True,
        )
        st.info("This sign-in link has expired. Please request a new sign-in link.")
        if st.button(
            "Return to sign in",
            key=f"{APP_KEY}-expired",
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
