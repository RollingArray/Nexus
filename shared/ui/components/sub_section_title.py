import os

import streamlit as st

from shared.config.constants import ICONS, ICONS_DIR


# ============================================================
# SUBSECTION TITLE
# ============================================================

def render_subsection_title(

    title,

    description=None
):

    st.markdown(
        """
        <style>

        .dl-subsection-title {

            font-size: 1rem;

            font-weight: 600;

            color: #60A5FA;
        }

        .dl-subsection-description {

            font-size: 0.85rem;

            color: #9CA3AF;

            margin-bottom: 0.75rem;

            border-bottom: 1px solid #374151;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    icon_col, title_col = st.columns(
        [1, 9]
    )

    sub_section_title_icon_path = os.path.join(

        ICONS_DIR,

        ICONS["icon_subsection"]
    )

    with icon_col:

        st.image(
            sub_section_title_icon_path,
            width=30
        )

    with title_col:

        st.markdown(

            f"""
            <div class='dl-subsection-title'>
                {title}
            </div>
            """,

            unsafe_allow_html=True
        )

    if description:

        st.markdown(

            f"""
            <div class='dl-subsection-description'>
                {description}
            </div>
            """,

            unsafe_allow_html=True
        )

    st.caption("")