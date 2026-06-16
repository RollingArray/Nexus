"""
Model Tag Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Manage model tag assignments.

Responsibilities:
-----------------
- Update model tags
- Persist tags to model metadata
"""

import os

from shared.config.storage import (
    load_json,
    save_json
)


# ============================================================
# UPDATE MODEL TAGS
# ============================================================

def update_model_tags(

    model_path,

    tags
):

    metadata_path = os.path.join(

        model_path,

        "metadata.json"
    )

    metadata = load_json(
        metadata_path
    )

    metadata["tags"] = sorted(

        list(
            set(tags)
        )
    )

    save_json(

        metadata_path,

        metadata
    )