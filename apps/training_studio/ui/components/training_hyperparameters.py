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

from apps.training_studio.config.model_catalog import MODEL_CATALOG, PARAMETER_RENDERERS
from apps.training_studio.ui.components.training_parameters.model_pipeline_selector import (
    render_model_pipeline_selector
)

from apps.training_studio.ui.components.training_parameters.lr_parameters import (
    render_lr_parameters
)

from apps.training_studio.ui.components.training_parameters.tfidf_parameters import (
    render_tfidf_parameters
)


# ============================================================
# TRAINING HYPERPARAMETERS
# ============================================================

def render_training_hyperparameters():

    # ========================================================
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

    catalog_entry = (
        MODEL_CATALOG[
            model_key
        ]
    )

    if model_key in PARAMETER_RENDERERS:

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