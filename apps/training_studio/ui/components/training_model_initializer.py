"""
Training Model Initializer

Author:
-------
Ranjoy Sen

Purpose:
--------
Allows users to either start a
new training workflow or initialize
configuration from an existing model.
"""

import os

import streamlit as st

from apps.model_registry_studio.core.registry_service import (
    load_registry
)

from apps.training_studio.core.model_initializer_service import (
    load_model_configuration
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.config.constants import (
    MATERIAL_ICONS
)


# ============================================================
# MODEL INITIALIZER
# ============================================================

def render_training_model_initializer():

    with st.container(border=True):

        render_section_title(

            "Training Initialization",

            """
            Start with a fresh configuration
            or reuse parameters from an
            existing trained model.
            """
        )

        mode = st.radio(

            "Initialization Mode",

            [

                "Start New Model",

                "Initialize From Existing Model"
            ],

            horizontal=True
        )

        # ====================================================
        # NEW MODEL
        # ====================================================

        if mode == "Start New Model":

            return None

        # ====================================================
        # LOAD EXISTING MODEL
        # ====================================================

        registry = load_registry()

        if not registry:

            st.info(
                "No trained models available.",
                icon=MATERIAL_ICONS["info"]
            )

            return None

        # ====================================================
        # MODEL LOOKUP
        # ====================================================

        model_lookup = {

            model["pipeline"]: model

            for model in registry
        }

        selected_pipeline = st.selectbox(

            "Base Model",

            options=list(
                model_lookup.keys()
            )
        )

        selected_model = model_lookup[
            selected_pipeline
        ]

        st.caption("selected_model")
        st.caption(selected_model)

        st.caption("selected_model path")
        st.caption(selected_model['path'])

        metadata_path = os.path.join(

            selected_model["path"],

            "metadata.json"
        )

        st.caption("Metadata")
        st.caption(metadata_path)

        st.caption("Exists")
        st.caption(os.path.exists(metadata_path))

        st.caption("Absolute")
        st.caption(os.path.abspath(metadata_path))

        config = load_model_configuration(

            selected_model["path"]
        )

        st.caption("Config")
        st.caption(config)

        if not config:

            st.error(

                "Unable to load the selected model configuration.",

                icon=MATERIAL_ICONS["error"]
            )

            return None

        config["source_model_id"] = (
            selected_model["model_id"]
        )

        st.success(

            f"Loaded {selected_pipeline}",

            icon=MATERIAL_ICONS["success"]
        )

        return config