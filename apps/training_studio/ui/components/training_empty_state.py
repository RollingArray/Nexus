import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.guideline import (
    render_guideline
)


# ============================================================
# EMPTY STATE
# ============================================================

def render_training_empty_state():

    with st.container(border=True):

        render_section_title(

            "⚙️ Training Results",

            """
            Training diagnostics, performance
            metrics, and model artifacts will
            appear here after execution.
            """
        )

        st.info(
            """
            No training results available.
            Configure datasets and execute
            training to generate a model.
            """,
            icon=MATERIAL_ICONS["info"]
        )

        render_guideline(

            title="Training Workflow",

            items=[

                "Select Tech and Non-Tech datasets.",

                "Configure model parameters.",

                "Execute model training.",

                "Review diagnostics and register the model."
            ]
        )