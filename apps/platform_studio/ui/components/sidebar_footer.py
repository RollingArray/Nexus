import os
import streamlit as st

from shared.config.constants import (

    APP_VERSION,

    ENVIRONMENT,

    COPYRIGHT_TEXT,

    ORG_LOGO_PATH,

    ICONS_DIR,

    ICONS
)

from apps.platform_studio.ui.components.sidebar_components import (
    render_quick_action
)

# ============================================================
# QUICK ACTIONS
# ============================================================

QUICK_ACTIONS = [

    {
        "label": "Docs",
        "icon": ICONS["docs"]
    },

    {
        "label": "Support",
        "icon": ICONS["support"]
    },

    {
        "label": "Logs",
        "icon": ICONS["logs"]
    }
]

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

    # ========================================================
    # QUICK ACTIONS
    # ========================================================

    c1, c2, c3 = st.sidebar.columns(3)

    for column, action in zip(

        [c1, c2, c3],

        QUICK_ACTIONS
    ):

        with column:

            icon_path = os.path.join(
                ICONS_DIR,
                action["icon"]
            )

            render_quick_action(

                label=action["label"],

                icon_path=icon_path
            )

    st.sidebar.divider()

    # ========================================================
    # ORGANIZATION LOGO
    # ========================================================

    if os.path.exists(ORG_LOGO_PATH):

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
