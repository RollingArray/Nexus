"""
User Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Entry point for User Studio.
"""

import streamlit as st

from apps.user_studio.ui.components.user_session_card import (
    render_user_session_card
)

from shared.config.constants import (
    APP_DESCRIPTION,
    APP_LOGO_PATH,
    COPYRIGHT_TEXT,
    ORG_LOGO_PATH
)

from shared.services.user_context_service import (
    UserContextService
)
from shared.ui.components.page_footer import render_page_footer


# ============================================================
# SCREEN
# ============================================================

def render_user_screen():

    left_column, center_column, right_column = st.columns(
        [3, 5, 3]
    )

    with center_column:

        # ========================================================
        # TOP SPACING
        # ========================================================

        st.write("")
        st.write("")
        st.write("")

        # ========================================================
        # APP
        # ========================================================

        logo_left, logo_center, logo_right = st.columns(
            [3, 4, 3]
        )

        with logo_center:

            st.image(
                APP_LOGO_PATH,
                use_container_width=True
            )

            st.caption(
                APP_DESCRIPTION
            )

        # ========================================================
        # SESSION
        # ========================================================

        st.write("")
        st.write("")

        request = (
            render_user_session_card()
        )

        # ========================================================
        # PUSH CONTENT DOWN
        # ========================================================

        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")

        # ========================================================
        # ORGANIZATION
        # ========================================================

        org_left, org_center, org_right = st.columns(
            [3, 4, 3]
        )

        with org_center:

            st.image(
                ORG_LOGO_PATH,
                use_container_width=True
            )

            st.caption(
                COPYRIGHT_TEXT
            )

    # ========================================================
    # LOGIN
    # ========================================================

    if request is None:

        return

    service = (
        UserContextService()
    )

    service.start_session(
        request
    )

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()

    st.rerun()