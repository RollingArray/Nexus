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

from apps.training_studio.ui.components.training_parameters.xgb_parameters import (
    render_xgb_parameters
)

from apps.training_studio.ui.components.training_parameters.embedding_parameters import (
    render_embedding_parameters
)
from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# TRAINING HYPERPARAMETERS
# ============================================================

def render_training_hyperparameters(
        scale_pos_weight=None,
        initial_config=None
):

    # ======================pipeline_config==================================
    # PIPELINE SELECTION
    # ========================================================

    pipeline_config = (
        render_model_pipeline_selector(
            initial_config
        )
    )

    model_key = (
        pipeline_config[
            "model_key"
        ]
    )

    # ========================================================
    # INITIAL VALUES
    # ========================================================

    model_params = {}

    vectorizer_params = {}

    if initial_config:

        model_params = (

            initial_config.get(
                "model_params",
                {}
            )
        )

        vectorizer_params = (

            initial_config.get(
                "vectorizer_params",
                {}
            )
        )


    # ========================================================
    # MODEL PARAMETERS
    # ========================================================

    if model_key in PARAMETER_RENDERERS:

        if model_key == "tfidf_xgb":

            training_params = (
                render_xgb_parameters(

                    scale_pos_weight=
                        scale_pos_weight,

                    initial_values=
                        model_params
                )
            )

        else:

            training_params = (

                PARAMETER_RENDERERS[
                    model_key
                ](

                    initial_values=
                        model_params
                )
            )

    else:

        st.info(
            "Pipeline-specific parameters coming soon.",
            icon=MATERIAL_ICONS["info"]
        )

        model_params = {}

    # ========================================================
    # FEATURE PARAMETERS
    # ========================================================

    feature_type = (

        pipeline_config.get(
            "feature_type",
            "tfidf"
        )
    )

    if feature_type == "embedding":

        feature_params = (
            render_embedding_parameters()
        )

    else:

        feature_params = (

            render_tfidf_parameters(

                initial_values=
                    vectorizer_params
            )
        )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        **pipeline_config,

        **training_params,

        **feature_params
    }