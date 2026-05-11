import streamlit as st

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
