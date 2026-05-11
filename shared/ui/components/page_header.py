import os
import streamlit as st

from shared.config.constants import (
    ICONS_DIR
)


# ============================================================
# PAGE HEADER
# ============================================================

def render_page_header(
    title,
    description,
    icon_name=None
):

    # -----------------------------
    # Custom Styling
    # -----------------------------
    st.markdown("""
        <style>
        .dl-page-header-title {
            font-size: 1.6rem;
            font-weight: 700;
        }

        .dl-page-header-description {
            color: #9CA3AF;
            font-size: 0.95rem;
            font-style: italic;
            border-left: 10px solid #374151;
            padding-left: 0.75rem;
            margin-left: 0.2rem;
            background-color: #1F2937;
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            border-radius: 5px;
        }
        .dl-page-header-icon-container {
            background-color: #1F2937;
            border-radius: 10px;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100px;
            padding: 0.5rem;
            margin-bottom: 1rem;
        }
        .dl-page-header-icon-container svg {
            width: 42px;
            height: 42px;
        }
        </style>
        """, unsafe_allow_html=True)

    # ========================================================
    # HEADER LAYOUT
    # ========================================================

    c1, c2 = st.columns(
        [1, 20]
    )

    # ========================================================
    # ICON
    # ========================================================

    with c1:

        if icon_name:

            icon_path = os.path.join(
                ICONS_DIR,
                icon_name
            )

            if os.path.exists(icon_path):

                with open(
                    icon_path,
                    "r"
                ) as f:

                    svg_data = f.read()

                st.markdown(
                    f"<div class='dl-page-header-icon-container'>"
                    f"{svg_data}"
                    f"</div>",
                    unsafe_allow_html=True
                )

    # ========================================================
    # TITLE + DESCRIPTION
    # ========================================================

    with c2:

        st.markdown(
            f"<div class='dl-page-header-title'>{title}</div>",
            unsafe_allow_html=True
        )
        st.markdown(
            f"<div class='dl-page-header-description'>{description}</div>",
            unsafe_allow_html=True
        )