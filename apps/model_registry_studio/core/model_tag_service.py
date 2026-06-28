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
from shared.utils.tag_utils import log_tag_activity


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

    # ========================================================
    # EXISTING TAGS
    # ========================================================

    existing_tags = metadata.get(

        "tags",

        []
    )

    updated_tags = sorted(

        set(tags)
    )

    metadata["tags"] = updated_tags

    save_json(

        metadata_path,

        metadata
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    added_tags = [

        tag

        for tag in updated_tags

        if tag not in existing_tags
    ]

    removed_tags = [

        tag

        for tag in existing_tags

        if tag not in updated_tags
    ]

    log_tag_activity(

        action="added",

        entity_type="model",

        entity_id=metadata["model_id"],

        entity_name=metadata["model_id"],

        tags=added_tags
    )

    log_tag_activity(

        action="removed",

        entity_type="model",

        entity_id=metadata["model_id"],

        entity_name=metadata["model_id"],

        tags=removed_tags
    )