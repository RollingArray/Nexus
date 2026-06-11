"""
Dataset Dependency Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Determines whether datasets are referenced
by trained models and therefore eligible
for deletion.

Rules:
------
- Active model usage blocks deletion
- Historical model usage is reported
"""

import os
import json

from shared.config.constants import (
    MODEL_STORAGE_PATH
)


# ============================================================
# DATASET DEPENDENCY CHECK
# ============================================================

def get_dataset_dependencies(
    dataset_id,
):

    dependent_models = []

    if not os.path.exists(
        MODEL_STORAGE_PATH
    ):

        return []

    # ========================================================
    # SCAN MODEL METADATA
    # ========================================================

    for model_id in os.listdir(
        MODEL_STORAGE_PATH
    ):

        metadata_path = os.path.join(

            MODEL_STORAGE_PATH,

            model_id,

            "metadata.json"
        )

        if not os.path.exists(
            metadata_path
        ):

            continue

        try:

            with open(
                metadata_path,
                "r"
            ) as f:

                metadata = json.load(
                    f
                )

            training_data = metadata.get(
                "training_data",
                {}
            )

            tech_dataset_id = (
                training_data.get(
                    "tech_dataset_id"
                )
            )

            nontech_dataset_id = (
                training_data.get(
                    "nontech_dataset_id"
                )
            )

            if dataset_id in [

                tech_dataset_id,

                nontech_dataset_id
            ]:

                dependent_models.append(
                    metadata.get(
                        "model_id",
                        model_id
                    )
                )

        except Exception:

            continue

    return dependent_models