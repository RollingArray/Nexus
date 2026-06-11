"""
Dataset Preview Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides dataset preview and
basic dataset profiling.

Features:
---------
- Dataset preview
- Row count
- Column count
- Label distribution
"""

import pandas as pd
import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# DATASET PREVIEW
# ============================================================

def render_dataset_preview():

    preview_path = st.session_state.get(
        "preview_dataset"
    )

    if not preview_path:

        return

    with st.container(border=True):

        # ====================================================
        # HEADER
        # ====================================================

        render_section_title(

            "⚙️ Dataset Preview",

            "Inspect dataset contents before training, validation, or archival decisions."
        )

        # ====================================================
        # LOAD DATASET
        # ====================================================

        try:

            df = pd.read_excel(
                preview_path
            )

        except Exception as e:

            st.error(
                f"Failed to load dataset: {e}"
            )

            return

        # ====================================================
        # DATA PREVIEW
        # ====================================================

        st.dataframe(

            df.head(50),

            use_container_width=True
        )

        # ====================================================
        # SUMMARY
        # ====================================================

        c1, c2 = st.columns(2)

        c1.metric(
            "Rows",
            len(df)
        )

        c2.metric(
            "Columns",
            len(df.columns)
        )

        # ====================================================
        # LABEL DISTRIBUTION
        # ====================================================

        if "Label" in df.columns:

            st.markdown(
                "##### Label Distribution"
            )

            st.bar_chart(
                df["Label"].value_counts()
            )

        # ====================================================
        # CLOSE
        # ====================================================

        if st.button(
            "Close Preview",
            use_container_width=True
        ):

            del st.session_state[
                "preview_dataset"
            ]

            st.rerun()