import streamlit as st

from apps.platform_studio.core.page_registry import PAGES

from apps.platform_studio.ui.components.sidebar_styles import inject_sidebar_styles

from apps.platform_studio.ui.components.sidebar_header import render_sidebar_header

from apps.platform_studio.ui.components.sidebar_navigation import (
    render_sidebar_navigation,
)

from apps.platform_studio.ui.components.sidebar_footer import render_sidebar_footer
from shared.config.constants import MATERIAL_ICONS
from shared.services.session_cleanup_service import SessionCleanupService
from shared.ui.components.page_footer import render_page_footer

# ============================================================
# MAIN NAVIGATION
# ============================================================


def render_navigation():

    inject_sidebar_styles()

    render_sidebar_header()

    selected_page = render_sidebar_navigation(PAGES)

    # ========================================================
    # PAGE TRANSITION
    # ========================================================

    previous_page = st.session_state.get("selected_page")

    if previous_page != selected_page:

        SessionCleanupService().cleanup(previous_page, selected_page)

    st.session_state["selected_page"] = selected_page

    render_sidebar_footer()

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()

    return selected_page


# ============================================================
# PAGE ROUTER
# ============================================================


def render_selected_page(page_name):

    page_config = PAGES.get(page_name)

    if not page_config:

        st.error(f"Unknown page: {page_name}", icon=MATERIAL_ICONS["error"])

        return

    render_page = page_config["renderer"]

    render_page()
