"""
Training Model Summary

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the metadata of the
selected base model used for
initializing a new training run.
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# MODEL SUMMARY
# ============================================================

def render_training_model_summary(
    config
):

    if not config:

        return

    with st.container(border=True):

        render_section_title(

            "📊 Base Model",

            """
            Reference model used to
            initialize the current
            training configuration.
            """
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(

            "Accuracy",

            f"{config['metrics']['accuracy'] * 100:.2f}%"
        )

        c2.metric(

            "Precision",

            f"{config['metrics']['precision'] * 100:.2f}%"
        )

        c3.metric(

            "Recall",

            f"{config['metrics']['recall'] * 100:.2f}%"
        )

        st.caption(

            f"""
            Model ID:
            {config['model_id']}
            """
        )