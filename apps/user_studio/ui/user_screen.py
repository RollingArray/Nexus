"""
User Screen
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Composes the passwordless sign-in page and its visual sections.

Responsibilities:
-----------------
- Apply login page styling
- Render the login hero and authentication sections
- Display authentication notices and errors
- Render the login footer
"""

import streamlit as st

from apps.user_studio.ui.login_styles import render_login_styles
from apps.user_studio.ui.sections.login_hero_section import (
    render_login_hero_section,
)
from apps.user_studio.ui.sections.login_form_section import (
    render_login_form_section,
)
from apps.user_studio.ui.sections.login_footer_section import (
    render_login_footer_section,
)


def render_user_screen():
    """Compose the application passwordless sign-in page."""

    render_login_styles()

    notice = st.session_state.pop("auth_notice", None)
    error = st.session_state.pop("auth_error", None)

    left_panel, right_panel = st.columns([1, 1], gap="large")

    with left_panel:
        render_login_hero_section()

    with right_panel:
        render_login_form_section(notice=notice, error=error)

    render_login_footer_section()
