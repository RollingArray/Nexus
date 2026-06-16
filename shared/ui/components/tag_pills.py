"""
Tag Pills Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Reusable tag rendering component for
datasets, models, and platform assets.

Responsibilities:
-----------------
- Render tags as visual pills
- Consistent styling across the platform
"""

import streamlit as st


# ============================================================
# TAG PILLS
# ============================================================

def render_tag_pills(
    tags
):

    # ========================================================
    # STYLES
    # ========================================================

    st.markdown(
        """
        <style>

        .dl-tag-pill {

            display:inline-block;
            padding:3px 10px;
            margin:2px;
            border-radius:14px;
            background:#E8F0FE;
            color:#1A73E8;
            font-size:12px;
            font-weight:500;
            white-space:nowrap;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    if not tags:

        st.caption("-")

        return

    tag_html = ""

    for tag in tags:
        tag_html += f"<span class='dl-tag-pill'>"
        tag_html += f"{tag}"
        tag_html += f"</span>"
    
    st.markdown(
        tag_html,
        unsafe_allow_html=True
    )