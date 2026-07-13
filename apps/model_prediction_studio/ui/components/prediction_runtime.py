"""
Prediction Runtime

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays runtime statistics
for prediction execution.
"""

import streamlit as st

from shared.ui.components.section_title import render_section_title

# ============================================================
# ACTIVE DEPLOYMENT
# ============================================================


def render_prediction_runtime(
    model_key, model_id, pipeline, version, accuracy, threshold, created_at
):

    with st.container(border=True):

        render_section_title(
            "Active Deployment", "Current production AI configuration."
        )

        c1, c2, c3 = st.columns([5, 2.5, 2.5])

        c1.metric(
            label="Active Model",
            value=model_key.upper(),
            delta=pipeline,
            help=f"""
            Model currently used by
            Prediction Studio
            """,
        )

        c2.metric(
            label="Threshold",
            value=f"{threshold:.2f}",
            help="""
            Production decision threshold
            used for runtime predictions.
            """,
        )

        c3.metric(
            label="Validation Accuracy",
            value=f"{accuracy:.1%}",
            help="""
            Accuracy achieved during
            model registration.
            """,
        )
