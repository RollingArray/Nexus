import os
import streamlit as st

from shared.config.constants import (

    APP_VERSION,

    ENVIRONMENT,

    COPYRIGHT_TEXT,

    ORG_LOGO_PATH
)

# ============================================================
# SIDEBAR FOOTER
# ============================================================

def render_sidebar_footer():

    st.sidebar.markdown(
        '<div class="sidebar-bottom">',
        unsafe_allow_html=True
    )

    st.sidebar.divider()

    # ========================================================
    # VERSION
    # ========================================================

    st.sidebar.caption(
        f"Version: {APP_VERSION}"
    )

    # ========================================================
    # ENVIRONMENT
    # ========================================================

    st.sidebar.error(
        f"🔴 {ENVIRONMENT}"
    )

    st.sidebar.divider()

    # ========================================================
    # ORGANIZATION LOGO
    # ========================================================

    if os.path.exists(
        ORG_LOGO_PATH
    ):

        st.sidebar.image(

            ORG_LOGO_PATH,

            width=150
        )

    # ========================================================
    # COPYRIGHT
    # ========================================================

    st.sidebar.caption(
        COPYRIGHT_TEXT
    )

    st.sidebar.markdown(
        '</div>',
        unsafe_allow_html=True
    )