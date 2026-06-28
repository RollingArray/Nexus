import streamlit as st

from shared.services.browser_storage_service import BrowserStorageService
from shared.services.user_context_service import (
    UserContextService
)


# ============================================================
# SIDEBAR USER PROFILE
# ============================================================

def render_sidebar_user_profile(
    container
):

    user = (
        UserContextService()
        .get_current_user()
    )

    # Save user_id to localstorage if not already available 
    if user:

        browser = BrowserStorageService()

        if browser.get_user_id() != user.user_id:

            browser.set_user_id(
                user.user_id
            )

    if not user:

        return

    initials = "".join(

        word[0].upper()

        for word in user.display_name.split()

        if word

    )[:2]

    avatar_column, details_column = container.columns(
        [1, 3]
    )

    with avatar_column:

        st.button(
            initials, 
            disabled=True
        )

    with details_column:

        st.button( 
            f"**{user.display_name}**" , 
            disabled=True, 
            use_container_width=True
        )

    container.divider()
