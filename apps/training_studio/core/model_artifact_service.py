"""
Model Artifact Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Persists trained model artifacts,
metadata, and registry entries.

Responsibilities:
-----------------
- Save model artifacts
- Save vectorizer artifacts
- Save label encoder
- Generate model metadata
- Update model registry
- Create versioned model identifiers
"""

import os
import joblib

from datetime import datetime

from sklearn.preprocessing import (
    LabelEncoder
)

from shared.config.storage import (
    load_json,
    save_json
)

from shared.config.constants import (
    MODEL_STORAGE_PATH,
    MODEL_REGISTRY_PATH
)

from shared.utils.serializer import (
    dump_json_safe
)

from apps.training_studio.core.metadata_builder import (
    build_model_metadata
)

from apps.training_studio.config.model_catalog import (
    MODEL_CATALOG
)

# ============================================================
# SAVE TRAINED MODEL
# ============================================================

def save_trained_model(

    model,

    vectorizer,

    model_key,

    params,

    results,

    dataset_info
):

    os.makedirs(
        MODEL_STORAGE_PATH,
        exist_ok=True
    )

    timestamp = (
        datetime.now()
        .strftime("%Y-%m-%d_%H-%M-%S")
    )

    catalog_entry = (
        MODEL_CATALOG[
            model_key
        ]
    )

    algo_short = (
        catalog_entry[
            "short_name"
        ]
    )

    model_id = (
        f"model_{algo_short}_{timestamp}"
    )

    model_dir = os.path.join(
        MODEL_STORAGE_PATH,
        model_id
    )

    os.makedirs(
        model_dir,
        exist_ok=True
    )

    # ========================================================
    # FILES
    # ========================================================

    model_path = os.path.join(
        model_dir,
        "model.pkl"
    )

    vectorizer_path = os.path.join(
        model_dir,
        "vectorizer.pkl"
    )

    encoder_path = os.path.join(
        model_dir,
        "label_encoder.pkl"
    )

    metadata_path = os.path.join(
        model_dir,
        "metadata.json"
    )

    # ========================================================
    # SAVE ARTIFACTS
    # ========================================================

    joblib.dump(
        model,
        model_path
    )

    joblib.dump(
        vectorizer,
        vectorizer_path
    )

    encoder = LabelEncoder()

    encoder.fit([
        "Tech Data",
        "No Tech Data"
    ])

    joblib.dump(
        encoder,
        encoder_path
    )

    # ========================================================
    # METADATA
    # ========================================================

    metadata = (
        build_model_metadata(

            model_id=model_id,

            model_key=model_key,

            pipeline=catalog_entry[
                "display_name"
            ],

            algorithm=catalog_entry[
                "algorithm"
            ],

            timestamp=timestamp,

            model=model,

            vectorizer=vectorizer,

            params=params,

            results=results,

            dataset_info=dataset_info
        )
    )

    dump_json_safe(
        metadata,
        metadata_path
    )

    # ========================================================
    # REGISTRY
    # ========================================================

    registry = load_json(
        MODEL_REGISTRY_PATH
    )

    registry.append({

        "model_id":
            model_id,

        "model_key":
            model_key,

        "pipeline":
            catalog_entry[
                "display_name"
            ],

        "accuracy":
            metadata["metrics"][
                "accuracy"
            ],

        "precision":
            metadata["metrics"][
                "precision"
            ],

        "recall":
            metadata["metrics"][
                "recall"
            ],

        "created_at":
            timestamp,

        "path":
            model_dir
    })

    save_json(
        MODEL_REGISTRY_PATH,
        registry
    )

    return {

        "model_dir":
            model_dir,

        "metadata":
            metadata
    }