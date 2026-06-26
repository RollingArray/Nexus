import streamlit as st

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

    if not user:

        return

    initials = "".join(

        word[0].upper()

        for word in user.display_name.split()

        if word

    )[:2]

    avatar_column, details_column = container.columns(
        [1, 4]
    )

    with avatar_column:

        st.markdown(
            f"""
            <div style="
                width:40px;
                height:40px;
                border-radius:50%;
                background:#;
                color:white;
                display:flex;
                align-items:center;
                justify-content:center;
                font-weight:bold;
                font-size:16px;
            ">
                {initials}
            </div>
            """,
            unsafe_allow_html=True
        )

    with details_column:

        st.markdown( f"**{user.display_name}**" )

    container.divider()
