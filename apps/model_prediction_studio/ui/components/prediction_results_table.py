"""
Prediction Results Table

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays prediction results
in a tabular format.
"""

import streamlit as st
import pandas as pd

from shared.config.constants import MATERIAL_ICONS
from shared.ui.components.dataframe_preview_dialog import (
    render_dataframe_preview_dialog,
)
from shared.ui.components.section_title import render_section_title

# ============================================================
# FILTER RESULTS
# ============================================================


def apply_prediction_filters(
    df, action_filter, min_confidence, search_column, search_value
):

    filtered_df = df.copy()

    # ========================================================
    # ACTION FILTER
    # ========================================================

    if action_filter != "All":

        filtered_df = filtered_df[filtered_df["Action"] == action_filter]

    # ========================================================
    # CONFIDENCE FILTER
    # ========================================================

    filtered_df = filtered_df[filtered_df["Confidence"] >= min_confidence]

    # ========================================================
    # SEARCH FILTER
    # ========================================================

    if search_column and search_value:

        filtered_df = filtered_df[
            filtered_df[search_column]
            .astype(str)
            .str.contains(search_value, case=False, na=False)
        ]

    return filtered_df


# ============================================================
# RESULTS TABLE
# ============================================================


def render_prediction_results_table(df, selected_columns, base_filename):

    with st.container(border=True):

        render_section_title("Prediction Results", "Runtime AI classification results.")

        # ====================================================
        # FILTERS
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            action_filter = st.selectbox(
                "Filter by Action",
                ["All", "Auto Process", "Needs Review"],
                key="prediction_action_filter",
            )

        with c2:

            min_confidence = st.slider(
                "Minimum Confidence (%)",
                min_value=0,
                max_value=100,
                value=0,
                step=1,
                key="prediction_conf_filter",
            )

        # ====================================================
        # SEARCH
        # ====================================================

        st.markdown("### 🔍 Search Records")

        s1, s2 = st.columns(2)

        with s1:

            search_column = st.selectbox(
                "Search Column",
                options=selected_columns,
                key="prediction_search_column",
            )

        with s2:

            search_value = st.text_input("Search Value", key="prediction_search_value")

        # ====================================================
        # FORMAT CONFIDENCE
        # ====================================================

        df_display = df.copy()

        df_display["Confidence"] = (df_display["Confidence"] * 100).round(1)

        # ====================================================
        # APPLY FILTERS
        # ====================================================

        filtered_df = apply_prediction_filters(
            df=df_display,
            action_filter=action_filter,
            min_confidence=min_confidence,
            search_column=search_column,
            search_value=search_value,
        )

        # ====================================================
        # DISPLAY COLUMNS
        # ====================================================

        display_columns = selected_columns + ["Prediction", "Confidence", "Action"]

        filtered_df = filtered_df[display_columns]

        filtered_df = filtered_df.sort_values(by="Confidence", ascending=False)

        # ====================================================
        # RESULTS
        # ====================================================

        if len(filtered_df) == len(df):

            label = f"View Prediction Results " f"({len(df):,} Records)"

        else:

            label = (
                f"View Filtered Results "
                f"({len(filtered_df):,} of {len(df):,} Records)"
            )

        if st.button(
            label,
            type="primary",
            use_container_width=True,
            icon=MATERIAL_ICONS["preview"],
        ):

            render_dataframe_preview_dialog(
                title="Prediction Results",
                description=("Runtime AI classification results."),
                dataframe=filtered_df,
                download_name=(f"{base_filename}_prediction_results"),
            )
