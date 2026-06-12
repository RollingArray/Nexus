"""
Model Pipeline Selector

Author:
-------
Ranjoy Sen

Purpose:
--------
Allows users to select the model
pipeline used for training.

Supported Pipelines:
-------------------
- TF-IDF + Logistic Regression
- TF-IDF + Random Forest
- TF-IDF + XGBoost
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from apps.training_studio.config.model_catalog import (
    MODEL_CATALOG
)


# ============================================================
# MODEL PIPELINE SELECTOR
# ============================================================

def render_model_pipeline_selector():

    with st.container(border=True):

        render_section_title(

            "⚙️ Model Pipeline",

            """
            Select the machine learning
            pipeline to train and evaluate.
            Pipelines combine feature
            extraction and classification
            strategies.
            """
        )

        model_key = st.selectbox(

            "Pipeline",

            options=list(
                MODEL_CATALOG.keys()
            ),

            format_func=lambda key:
                MODEL_CATALOG[key][
                    "display_name"
                ]
        )

        selected_pipeline = (
            MODEL_CATALOG[
                model_key
            ]
        )

        st.caption(

            f"""
            Selected Pipeline:
            {selected_pipeline['display_name']}
            """
        )

        return {

            "model_key":
                model_key,

            "pipeline":
                selected_pipeline[
                    "display_name"
                ]
        }