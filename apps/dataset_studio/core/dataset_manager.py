"""
Dataset Management Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Handles dataset persistence and
metadata registration.

Responsibilities:
-----------------
- Persist uploaded datasets
- Register dataset metadata
- Retrieve registered datasets
"""

import os

from shared.config.storage import (
    load_json,
    save_json
)

from shared.config.constants import (

    DATASET_METADATA_PATH,

    DATASET_STORAGE_PATH
)

from apps.dataset_studio.core.dataset_naming import (
    generate_versioned_filename
)

from apps.dataset_studio.core.dataset_metadata import (
    create_dataset_record
)

from shared.services.activity_logger import (
    log_activity
)
from shared.utils.version_utils import (
    create_artifact_version
)

# ============================================================
# REGISTER DATASET
# ============================================================

def register_dataset(

    file,

    df,

    dataset_type
):

    metadata = load_json(
        DATASET_METADATA_PATH
    )

    # ========================================================
    # FILE NAMING
    # ========================================================

    artifact = create_artifact_version()

    filename = generate_versioned_filename(

        dataset_type,

        artifact.version
    )

    path = os.path.join(

        DATASET_STORAGE_PATH,

        filename
    )

    # ========================================================
    # SAVE DATASET
    # ========================================================

    os.makedirs(

        DATASET_STORAGE_PATH,

        exist_ok=True
    )

    df.to_excel(

        path,

        index=False
    )

    # ========================================================
    # CREATE METADATA RECORD
    # ========================================================

    record = create_dataset_record(

        artifact=artifact,

        dataset_type=dataset_type,

        filename=filename,

        path=path,

        row_count=len(df)
    )

    # ========================================================
    # UPDATE REGISTRY
    # ========================================================

    metadata.append(
        record
    )

    save_json(

        DATASET_METADATA_PATH,

        metadata
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    log_activity(

        event_type=
            "dataset_created",

        entity_type=
            "dataset",

        entity_id=
            record[
                "dataset_id"
            ],

        message=
            (
                f"Created "
                f"{record['display_name']}"
            ),

        metadata={

            "dataset_type":
                dataset_type,

            "row_count":
                len(df),

            "filename":
                filename
        }
    )

    return record


# ============================================================
# GET DATASETS
# ============================================================

def get_datasets():

    return load_json(
        DATASET_METADATA_PATH
    )