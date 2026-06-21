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
# TRAINING CONTROLS
# ============================================================

def render_training_controls():

    with st.container(border=True):
        render_section_title(

            "⚙️ Execute Training",

            """
            Train a machine learning model using the
            selected datasets and configuration.
            """
        )

        render_guideline(

            title="Training Process",

            items=[

                "Datasets will be combined into a single training corpus.",

                "Text features will be generated using TF-IDF vectorization.",

                "Training metrics and diagnostics will be generated automatically.",

                "Trained models can be registered for deployment after review."
            ]
        )

        return st.button(

            "Train Model",

            use_container_width=True,

            type="primary",

            icon=MATERIAL_ICONS["train"]
        )