"""
Login Footer Section
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the application copyright information on the login page.

Responsibilities:
-----------------
- Render the centered login page footer
"""

import streamlit as st

from shared.config.constants import APP_VERSION, COPYRIGHT_TEXT


def render_login_footer_section():
    """Render the centered application copyright footer."""

    footer_left, footer_center, footer_right = st.columns([1, 2, 1])

    with footer_center:
        st.markdown(
            (
                f'<div class="app-footer">'
                f'<div class="app-version">{APP_VERSION}</div>'
                f"<div>{COPYRIGHT_TEXT}</div>"
                f"</div>"
            ),
            unsafe_allow_html=True,
        )
