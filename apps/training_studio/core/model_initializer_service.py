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

from shared.config.constants import (
    MODEL_STORAGE_PATH
)


# ============================================================
# LOAD MODEL CONFIGURATION
# ============================================================

def load_model_configuration(
    model_id
):

    metadata_path = os.path.join(

        MODEL_STORAGE_PATH,

        model_id,

        "metadata.json"
    )

    if not os.path.exists(
        metadata_path
    ):

        return None

    with open(
        metadata_path,
        "r"
    ) as f:

        metadata = json.load(
            f
        )

    return {

        "model_id":
            metadata["model_id"],

        "parent_model_id":
            metadata.get(
                "parent_model_id"
            ),
            
        "model_key":
            metadata.get(
                "model_key"
            ),

        "pipeline":
            metadata.get(
                "pipeline"
            ),

        "metrics":
            metadata.get(
                "metrics",
                {}
            ),

        "model_params":
            metadata.get(
                "model_params",
                {}
            ),

        "vectorizer_params":
            metadata.get(
                "vectorizer_params",
                {}
            )
    }