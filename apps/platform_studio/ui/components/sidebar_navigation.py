import os
import streamlit as st

from shared.config.constants import (
    ICONS_DIR
)

from apps.platform_studio.ui.components.sidebar_components import (
    render_sidebar_nav_button
)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

def render_sidebar_navigation(
    pages
):

    # ========================================================
    # DEFAULT PAGE
    # ========================================================

    if "active_page" not in st.session_state:

        st.session_state.active_page = (
            "Dataset Studio"
        )

    # ========================================================
    # NAVIGATION ITEMS
    # ========================================================

    for page_name, page_config in pages.items():

        icon_path = os.path.join(

            ICONS_DIR,

            page_config["icon"]
        )

        is_selected = (

            st.session_state.active_page
            == page_name
        )

        clicked = (

            render_sidebar_nav_button(

                page_name=page_name,

                icon_path=icon_path,

                is_selected=is_selected
            )
        )

        if clicked:

            st.session_state.active_page = (
                page_name
            )

            st.rerun()

    # ========================================================
    # ACTIVE PAGE
    # ========================================================

    return st.session_state.active_page
