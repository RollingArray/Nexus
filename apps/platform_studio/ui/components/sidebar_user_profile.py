"""
Sidebar User Profile
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the authenticated user's identity and provides access to profile and session controls.

Responsibilities:
-----------------
- Load the authenticated user context
- Display user identity in the application sidebar
- Provide profile access and sign-out controls
"""

import streamlit as st

from apps.platform_studio.ui.components.user_profile import (
    show_profile_dialog,
)
from shared.services.activity_logger import log_activity
from shared.services.user_context_service import UserContextService


def render_sidebar_user_profile(container):
    """Render the profile entry point and sign-out control."""
    service = UserContextService()
    user = service.get_current_user()

    if user is None:
        return

    display_name = user.display_name or user.email

    avatar_column, details_column = container.columns([1, 3])

    initials = "".join(
        part[0].upper()
        for part in display_name.split()
        if part
    )[:2] or "U"

    with avatar_column:
        st.button(
            initials,
            disabled=True,
            key="sidebar_user_avatar",
        )

    with details_column:
        if st.button(
            display_name,
            use_container_width=True,
            key="sidebar_user_profile",
            help="View your profile",
        ):
            show_profile_dialog(
                display_name=display_name,
                email=user.email,
                profile=user.ad_profile or {},
            )

    if container.button("Sign out", use_container_width=True):
        try:
            log_activity(
                event_type="user_signed_out",
                entity_type="user",
                entity_id=user.user_id,
                message=f"{display_name} signed out",
                actor_user_id=user.user_id,
            )
        except Exception:
            st.session_state["auth_audit_warning"] = (
                "The sign-out event could not be recorded. "
                "Please notify the application administrator."
            )

        # Prevent browser JWT restoration after logout.
        st.session_state["auth_logout_pending"] = True
        service.end_session()
        st.session_state["auth_notice"] = "You have signed out."

    container.divider()
