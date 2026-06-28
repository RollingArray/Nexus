"""
Dataset Tag Service

Author:
-------
Ranjoy Sen

Purpose:
-----------------

Responsibilities:
-----------------
- Update dataset tags
- Persist tags to metadata
"""

from shared.config.constants import (
    DATASET_METADATA_PATH
)

from shared.config.storage import (
    load_json,
    save_json
)

from shared.utils.tag_utils import log_tag_activity

# ============================================================
# UPDATE DATASET TAGS
# ============================================================

def update_dataset_tags(

    dataset_id,

    tags
):

    metadata = load_json(
        DATASET_METADATA_PATH
    )

    for dataset in metadata:

        if dataset["dataset_id"] != dataset_id:

            continue

        # ====================================================
        # EXISTING TAGS
        # ====================================================

        existing_tags = dataset.get(

            "tags",

            []
        )

        # ====================================================
        # UPDATE TAGS
        # ====================================================

        dataset["tags"] = sorted(

            tags
        )

        # ====================================================
        # ACTIVITY
        # ====================================================

        added_tags = [

            tag

            for tag in tags

            if tag not in existing_tags
        ]

        removed_tags = [

            tag

            for tag in existing_tags

            if tag not in tags
        ]

        if added_tags:

            log_tag_activity(

                action="added",

                entity_type="dataset",

                entity_id=dataset_id,

                entity_name=dataset["display_name"],

                tags=added_tags
            )

        if removed_tags:

            log_tag_activity(

                action="removed",

                entity_type="dataset",

                entity_id=dataset_id,

                entity_name=dataset["display_name"],

                tags=removed_tags
            )

        break

    save_json(

        DATASET_METADATA_PATH,

        metadata
    )