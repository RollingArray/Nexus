import os

import streamlit as st

from shared.config.constants import ICONS, ICONS_DIR


# ============================================================
# SECTION TITLE
# ============================================================

def render_section_title(

    title = None,

    tooltip = None
):

    # ========================================================
    # STYLES
    # ========================================================

    
    st.markdown(
        """
        <style>

        .dl-section-title-container {

            margin-bottom: 1rem;
        }

        .dl-section-title {

            font-size: 1.15rem;

            font-weight: 700;

            color: #E5E7EB;

            margin-bottom: 0.35rem;
        }

        .dl-section-tooltip {

            color: #9CA3AF;

            font-size: 0.9rem;

            font-style: italic;

            border-left: 5px solid #374151;

            padding-left: 0.65rem;

            background-color: #1F2937;

            padding-top: 0.35rem;

            padding-bottom: 0.35rem;

            border-radius: 5px;
        }

        .dl-section-divider {

            margin-top: 0.9rem;

            margin-bottom: 0rem;

            border: none;

            border-top: 1px solid #262730;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    # ========================================================
    # COMPONENT
    # ========================================================

    st.markdown(

        f"<div class='dl-section-title-container'>",

        unsafe_allow_html=True
    )

    icon_col, title_col = st.columns(
        [1, 9]
    )

    section_title_icon_path = os.path.join(

        ICONS_DIR,

        ICONS["icon_section"]
    )

    with icon_col:

        if title:
            st.image(
                section_title_icon_path,
                width=30
            )

    with title_col:
        if title:
            st.markdown(

                f"<div class='dl-section-title'>"
                f"{title}"
                f"</div>",

                unsafe_allow_html=True
            )
    if tooltip:
        st.markdown(

            f"<div class='dl-section-tooltip'>"
            f"{tooltip}"
            f"</div>",
            unsafe_allow_html=True
        )
    
    st.markdown(

        f"<hr class='dl-section-divider'>"

        f"</div>",

        unsafe_allow_html=True
    )
