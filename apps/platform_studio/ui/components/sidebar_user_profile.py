"""Display the authenticated user and provide sign-out."""

import streamlit as st

from shared.services.user_context_service import UserContextService
from shared.services.activity_logger import log_activity


def render_sidebar_user_profile(container):
    service = UserContextService()
    user = service.get_current_user()

    if not user:
        return

    initials = "".join(
        word[0].upper()
        for word in (user.display_name or user.email).split()
        if word
    )[:2]

    avatar_column, details_column = container.columns([1, 3])

    with avatar_column:
        st.button(initials or "U", disabled=True)

    with details_column:
        st.button(
            f"**{user.display_name or user.email}**",
            disabled=True,
            use_container_width=True,
        )

    if container.button("Sign out", use_container_width=True):
        try:
            log_activity(
                event_type="user_signed_out",
                entity_type="user",
                entity_id=user.user_id,
                message=f"{user.display_name or user.email} signed out",
                actor_user_id=user.user_id,
            )
        except Exception:
            st.session_state["auth_audit_warning"] = (
                "The sign-out event could not be recorded. "
                "Please notify the application administrator."
            )

        # Mark logout before clearing state so JWT restoration is skipped.
        st.session_state["auth_logout_pending"] = True
        service.end_session()
        st.session_state["auth_notice"] = "You have signed out."

    container.divider()
