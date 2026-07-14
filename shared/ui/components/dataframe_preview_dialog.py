"""
DataFrame Preview Dialog

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays a reusable preview of a
DataFrame with summary statistics
and download capability.

Responsibilities:
-----------------
- Display DataFrame preview
- Display record statistics
- Support dataset download
- Optionally render charts
"""

from io import BytesIO

import pandas as pd
import streamlit as st

from shared.config.constants import MATERIAL_ICONS

from shared.services.dialog_service import close_dialog

from shared.ui.components.section_title import render_section_title

from datetime import datetime

# ============================================================
# DATAFRAME PREVIEW DIALOG
# ============================================================


@st.dialog("Data Preview", width="large")
def render_dataframe_preview_dialog(
    title: str,
    description: str,
    dataframe: pd.DataFrame,
    download_name: str = "dataset.xlsx",
    preview_rows: int = 10,
    show_label_distribution: bool = False,
):

    # ========================================================
    # HEADER
    # ========================================================

    render_section_title(title, description)

    total_rows = len(dataframe)

    total_columns = len(dataframe.columns)

    preview = min(preview_rows, total_rows)

    # ========================================================
    # SUMMARY
    # ========================================================

    # ========================================================
    # DATASET SUMMARY
    # ========================================================

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(label="Total Records", value=f"{total_rows:,}")

    with c2:

        st.metric(label="Columns", value=f"{total_columns:,}")

    with c3:

        st.metric(label="Displaying", value=f"{preview:,}", delta="Preview")

    # ========================================================
    # DATA PREVIEW
    # ========================================================

    st.dataframe(dataframe.head(preview), use_container_width=True, hide_index=True)

    # ========================================================
    # LABEL DISTRIBUTION
    # ========================================================

    if show_label_distribution and "Label" in dataframe.columns:

        st.divider()

        st.subheader("Label Distribution")

        st.bar_chart(dataframe["Label"].value_counts())

    # ========================================================
    # ACTIONS
    # ========================================================

    c1, c2 = st.columns(2)

    with c1:

        buffer = BytesIO()

        dataframe.to_excel(buffer, index=False)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        download_name = f"{download_name}_{timestamp}.xlsx"

        st.download_button(
            "Download Complete Dataset",
            type="primary",
            data=buffer.getvalue(),
            file_name=download_name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
            icon=MATERIAL_ICONS["download"],
        )

    with c2:

        if st.button(
            "Close",
            type="secondary",
            use_container_width=True,
            icon=MATERIAL_ICONS["close"],
        ):

            close_dialog()

            st.rerun()
