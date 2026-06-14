"""
Training Hyperparameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Aggregates pipeline-specific and
shared training configuration
components into a single payload.
"""

import streamlit as st

from apps.training_studio.config.model_catalog import (
    PARAMETER_RENDERERS
)
from apps.training_studio.ui.components.training_parameters.model_pipeline_selector import (
    render_model_pipeline_selector
)

from apps.training_studio.ui.components.training_parameters.tfidf_parameters import (
    render_tfidf_parameters
)
from apps.training_studio.ui.components.training_parameters.xgb_parameters import render_xgb_parameters


# ============================================================
# TRAINING HYPERPARAMETERS
# ============================================================

def render_training_hyperparameters(
        scale_pos_weight=None
):

    # ======================pipeline_config==================================
    # PIPELINE SELECTION
    # ========================================================

    pipeline_config = (
        render_model_pipeline_selector()
    )

    model_key = (
        pipeline_config[
            "model_key"
        ]
    )

    # ========================================================
    # MODEL PARAMETERS
    # ========================================================

    if model_key in PARAMETER_RENDERERS:

        if model_key == "tfidf_xgb":

            model_params = (
                render_xgb_parameters(
                    scale_pos_weight
                )
            )

        else:

            model_params = (
                PARAMETER_RENDERERS[
                    model_key
                ]()
            )

    else:

        st.info(
            "Pipeline-specific parameters coming soon."
        )

        model_params = {}

    # ========================================================
    # TF-IDF PARAMETERS
    # ========================================================

    tfidf_params = (
        render_tfidf_parameters()
    )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        **pipeline_config,

        **model_params,

        **tfidf_params
    }