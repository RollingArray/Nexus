"""
Documentation Navigation

Author:
-------
Ranjoy Sen

Purpose:
--------
Reusable navigation component
for Documentation Studio.
"""

import streamlit as st

from shared.domain.models.documentation_navigation_item_model import (
    DocumentationNavigationItemModel
)


# ============================================================
# DOCUMENTATION NAVIGATION
# ============================================================

def render_documentation_navigation(

    title: str,

    items: list[
        DocumentationNavigationItemModel
    ],

    session_key: str

) -> str:

    # ========================================================
    # INITIALIZE SELECTION
    # ========================================================

    if (
        session_key
        not in st.session_state
    ):

        st.session_state[
            session_key
        ] = items[0].key

    # ========================================================
    # TITLE
    # ========================================================

    st.markdown(
        f"### {title}"
    )

    st.divider()

    # ========================================================
    # NAVIGATION ITEMS
    # ========================================================

    for item in items:

        is_selected = (

            st.session_state[
                session_key
            ]

            ==

            item.key
        )

        label = item.title

        if item.subtitle:

            label += (
                f"\n\n"
                f":gray[{item.subtitle}]"
            )

        if st.button(

            label,

            key=f"{session_key}_{item.key}",

            type=(
                "primary"
                if is_selected
                else "secondary"
            ),

            use_container_width=True

        ):

            st.session_state[
                session_key
            ] = item.key

            st.rerun()

    return st.session_state[
        session_key
    ]