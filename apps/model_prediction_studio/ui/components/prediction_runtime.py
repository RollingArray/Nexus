import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.utils.model_utils import (
    format_model_version
)

# ============================================================
# ACTIVE DEPLOYMENT
# ============================================================

def render_prediction_runtime(
    model_key,
    model_id,
    pipeline,
    accuracy,
    threshold,
    created_at
):

    with st.container(border=True):

        render_section_title(
            "🟢 Active Deployment",
            "Current production AI configuration."
        )

        model_version = format_model_version(
            created_at
        )
                
        c1, c2, c3, c4 = st.columns(4)

        c1.metric(

            label="Active Model",

            value=model_key.upper(),

            delta=pipeline,

            help=f"""
            Model currently used by
            Prediction Studio
            """
        )

        c2.metric(

            label="Model Version",

            value=model_version,

            help="version of the active model"
        )

        c3.metric(

            label="Threshold",

            value=f"{threshold:.2f}",

            help="""
            Production decision threshold
            used for runtime predictions.
            """
        )

        c4.metric(

            label="Validation Accuracy",

            value=f"{accuracy:.1%}",

            help="""
            Accuracy achieved during
            model registration.
            """
        )

        