"""
User Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Composes the passwordless sign-in page and its visual sections.

Responsibilities:
-----------------
- Apply login page styling
- Render the login hero
- Select the normal sign-in or callback section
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
from apps.user_studio.ui.sections.login_callback_section import (
    render_login_callback_section,
)
from apps.user_studio.ui.sections.login_link_used_section import (
    render_section as render_link_used_section,
)
from apps.user_studio.ui.sections.login_link_expired_section import (
    render_section as render_link_expired_section,
)
from apps.user_studio.ui.sections.login_invalid_link_section import (
    render_section as render_invalid_link_section,
)
from apps.user_studio.ui.sections.login_ad_unavailable_section import (
    render_section as render_ad_unavailable_section,
)
from apps.user_studio.ui.sections.login_verification_failed_section import (
    render_section as render_verification_failed_section,
)
from apps.user_studio.ui.sections.login_footer_section import (
    render_login_footer_section,
)


def render_user_screen(verifying=False):
    """Compose the application passwordless sign-in page."""

    render_login_styles()

    notice = st.session_state.pop("auth_notice", None)
    error_state = st.session_state.get("auth_error_state")

    left_panel, right_panel = st.columns([1, 1], gap="large")

    with left_panel:
        render_login_hero_section()

    with right_panel:
        if verifying:
            render_login_callback_section()
        elif error_state == "already_used":
            render_link_used_section()
        elif error_state == "expired":
            render_link_expired_section()
        elif error_state == "invalid":
            render_invalid_link_section()
        elif error_state == "ad_unavailable":
            render_ad_unavailable_section()
        elif error_state == "verification_failed":
            render_verification_failed_section()
        else:
            render_login_form_section(notice=notice)

    render_login_footer_section()
