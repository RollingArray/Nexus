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
import uuid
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

from shared.services.activity_logger import (
    log_activity
)
from shared.utils.version_utils import create_artifact_version, format_filename_version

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

    artifact = create_artifact_version()
    
    os.makedirs(
        MODEL_STORAGE_PATH,
        exist_ok=True
    )


    catalog_entry = (
        MODEL_CATALOG[
            model_key
        ]
    )

    display_name = (

        f"{catalog_entry['display_name']} "

        f"(v{artifact.version})"
    )

    algo_short = (
        catalog_entry[
            "short_name"
        ]
    )

    model_id = str(
        uuid.uuid4()
    )

    folder_name = (

        f"model_{algo_short}"

        f"__v"

        f"{format_filename_version(artifact.version)}"
    )

    model_dir = os.path.join(

        MODEL_STORAGE_PATH,

        folder_name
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

    if vectorizer is not None:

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

            pipeline=display_name,

            algorithm=catalog_entry[
                "algorithm"
            ],

            version=artifact.version,

            timestamp=artifact.created_at,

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
            display_name,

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
            artifact.created_at,

        "path":
            model_dir,
        
        "is_active":
            False
    })

    # Save updated registry

    save_json(
        MODEL_REGISTRY_PATH,
        registry
    )

    # ========================================================
    # ACTIVITY MESSAGE
    # ========================================================

    parent_model_id = (
        metadata.get(
            "parent_model_id"
        )
    )

    if parent_model_id:

        activity_message = (

            f"Created "
            f"{model_id} "
            f"from "
            f"{parent_model_id}"
        )

    else:

        activity_message = (

            f"Created "
            f"{model_id}"
        )
        
    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    log_activity(

        event_type=
            "model_trained",

        entity_type=
            "model",

        entity_id=
            model_id,

        message=
            activity_message,

        metadata={

            "model_key":
                model_key,

            "pipeline":
                display_name,

            "accuracy":
                metadata[
                    "metrics"
                ][
                    "accuracy"
                ],

            "parent_model_id":
                metadata.get(
                    "parent_model_id"
                )
        }
    )

    return {

        "model_dir":
            model_dir,

        "metadata":
            metadata
    }