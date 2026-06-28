"""
Confusion Matrix Dialog

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the records associated
with a selected confusion
matrix outcome.
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# CONFUSION MATRIX DIALOG
# ============================================================

@st.dialog(
    "Confusion Matrix Details",
    width="large"
)
def render_confusion_matrix_dialog(

    title: str,

    description: str,

    df

):

    render_section_title(

        title,

        description
    )

    st.metric(

        label="Records",

        value=f"{len(df):,}"
    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True
    )