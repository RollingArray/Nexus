"""
Profile Dialog
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Coordinates the rendering of the authenticated user's read-only profile dialog.

Responsibilities:
-----------------
- Retrieve the authenticated user profile
- Compose the profile dialog sections
- Render the profile dialog
"""

import streamlit as st

from apps.platform_studio.ui.components.user_profile.profile_header import (
    render_profile_header,
)
from apps.platform_studio.ui.components.user_profile.profile_sections import (
    render_profile_sections,
)


@st.dialog("Your profile", width="large")
def show_profile_dialog(
    display_name: str,
    email: str,
    profile: dict,
) -> None:
    """Display the authenticated user's read-only profile."""
    render_profile_header(display_name, email)

    st.caption("Corporate directory information · Read only")
    st.divider()

    render_profile_sections(profile)

    st.divider()

    if st.button("Close", use_container_width=True):
        st.rerun()
