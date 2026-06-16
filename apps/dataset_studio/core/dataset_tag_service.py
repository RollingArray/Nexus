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

        if (

            dataset["dataset_id"]
            == dataset_id

        ):

            dataset["tags"] = (
                sorted(
                    list(
                        set(tags)
                    )
                )
            )

            break

    save_json(

        DATASET_METADATA_PATH,

        metadata
    )