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

from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.services.dialog_service import (
    get_dialog_payload,
    close_dialog
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# DATASET PREVIEW
# ============================================================

@st.dialog(
    "⚙️ Dataset Preview",
    width="large"
)
def render_dataset_preview():

    print("Opening Dataset Preview Dialog")

    payload = (
        get_dialog_payload()
    )

    if not payload:

        return

    preview_path = (
        payload["file_path"]
    )

    if not preview_path:

        return

   

    # ====================================================
    # HEADER
    # ====================================================

    render_section_title(

        None,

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
            f"Failed to load dataset: {e}",
            icon=MATERIAL_ICONS["error"]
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

    st.divider()

    if st.button(

        "Close",

        type="secondary",

        use_container_width=True,

        icon=MATERIAL_ICONS["close"]
    ):

        close_dialog()

        st.rerun()