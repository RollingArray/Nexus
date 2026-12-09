"""
Corporate directory unavailable

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the temporarily unavailable authentication experience.

Responsibilities:
-----------------
- Explain the authentication outcome
- Provide a clear next action
"""

import streamlit as st

from shared.config.constants import APP_KEY, APP_NAME


def render_section():
    """Render the dedicated temporarily unavailable screen."""
    with st.container(key=f"{APP_KEY}-auth-card"):
        st.markdown(
            '<div class="app-auth-overline">'
            "SECURE WORKSPACE ACCESS</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h2 class="app-auth-title">Corporate directory unavailable</h2>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="app-auth-description">'
            "temporarily unavailable"
            "</p>",
            unsafe_allow_html=True,
        )
        st.info("We could not verify your corporate identity because the corporate directory is temporarily unavailable. Your sign-in link has not been consumed. Please try again while the link is still valid.")
        if st.button(
            "Return to sign in",
            key=f"{APP_KEY}-temporarily-unavailable",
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
