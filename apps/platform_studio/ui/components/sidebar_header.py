import streamlit as st

from apps.platform_studio.ui.components.sidebar_user_profile import render_sidebar_user_profile
from shared.config.constants import (
    APP_LOGO_PATH,
    APP_DESCRIPTION
)


# ============================================================
# SIDEBAR HEADER
# ============================================================

def render_sidebar_header():

    st.sidebar.image(
        APP_LOGO_PATH,
        use_container_width=True
    )

    st.sidebar.caption(
        APP_DESCRIPTION
    )

    st.sidebar.divider()

    render_sidebar_user_profile(
        st.sidebar
    )
