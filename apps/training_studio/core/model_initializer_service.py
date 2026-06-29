"""
Model Initializer Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Loads model metadata and extracts
training configuration for reuse
during model retraining.
"""

import json
import os
import streamlit as st


# ============================================================
# LOAD MODEL CONFIGURATION
# ============================================================

def load_model_configuration(
    model_path
):

    metadata_path = os.path.join(

        model_path,

        "metadata.json"
    )

    if not os.path.exists(
        metadata_path
    ):

        return None

    st.caption("Opening metadata...")

    with open(
        metadata_path,
        "r"
    ) as f:

        metadata = json.load(f)

    st.caption("Metadata loaded")

    st.json(metadata)

    st.caption("Building configuration...")

    config = {

        "model_id":
            metadata["model_id"],

        "parent_model_id":
            metadata.get("parent_model_id"),

        "model_key":
            metadata.get("model_key"),

        "pipeline":
            metadata.get("pipeline"),

        "metrics":
            metadata.get("metrics", {}),

        "model_params":
            metadata.get("model_params", {}),

        "vectorizer_params":
            metadata.get("vectorizer_params", {})
    }

    st.caption("Returning configuration")

    st.json(config)

    return config