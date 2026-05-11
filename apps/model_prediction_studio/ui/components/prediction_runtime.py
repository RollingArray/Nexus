import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# ACTIVE DEPLOYMENT
# ============================================================

def render_prediction_runtime(
    model_id,
    threshold
):

    with st.container(border=True):

        render_section_title(
            "🟢 Active Deployment",
            "Current production AI configuration."
        )

        c1, c2 = st.columns(2)

        c1.success(
            f"""
            Active Model

            {model_id}
            """
        )

        c2.info(
            f"""
            Deployment Threshold

            {threshold:.2f}
            """
        )