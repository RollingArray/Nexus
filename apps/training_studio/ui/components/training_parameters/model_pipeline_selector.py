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
- TF-IDF + Support Vector Machine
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

def render_model_pipeline_selector(
        initial_config=None
):

    # ============================================================
    # INITIAL VALUES
    # ============================================================
    selected_index = 0

    if initial_config:

        saved_model_key = (
            initial_config.get(
                "model_key"
            )
        )

        model_keys = list(
            MODEL_CATALOG.keys()
        )

        if saved_model_key in model_keys:

            selected_index = (
                model_keys.index(
                    saved_model_key
                )
            )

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

        disabled = (
            initial_config is not None
        )
        model_key = st.selectbox(

            "Model Pipeline",

            options=list(
                MODEL_CATALOG.keys()
            ),

            index=selected_index,

            disabled=disabled,

            format_func=lambda key:
                MODEL_CATALOG[key][
                    "display_name"
                ]
            ,
            help="""
                Select the machine learning 
                pipeline to train and evaluate. 
                Pipelines combine feature 
                extraction and classification 
                strategies."
            """
        )

        selected_pipeline = (
            MODEL_CATALOG[
                model_key
            ]
        )

        if initial_config:

            st.caption(
                """
                Pipeline is locked because
                training has been initialized
                from an existing model.
                """
            )
        else:
            
            st.caption(

                f"""
                Selected Pipeline:
                {selected_pipeline['display_name']}
                The selected pipeline will be
                used to train and evaluate the
                model. Once training is
                initialized, the pipeline
                cannot be changed.
                """
            )

        return {

            "model_key":
                model_key,

            "pipeline":
                selected_pipeline[
                    "display_name"
                ],

            "feature_type":
                selected_pipeline.get(
                    "feature_type",
                    "tfidf"
                )
        }