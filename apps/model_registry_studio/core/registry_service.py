"""
Model Registry Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Registry operations for trained models.

Responsibilities:
-----------------
- Load registry
- Load model metadata
- Manage active model assignment
"""

import json
import os
from shared.config.constants import (
    MODEL_REGISTRY_PATH
)
from shared.config.storage import (
    save_json
)
from shared.services.activity_logger import (
    log_activity
)

#===========================================================
# LOAD REGISTRY

def load_registry():
    if not os.path.exists(MODEL_REGISTRY_PATH):
        return []
    with open(
        MODEL_REGISTRY_PATH,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)

#===========================================================
# LOAD MODEL METADATA
#===========================================================
def load_metadata(model_path):
    meta_path = os.path.join(model_path, "metadata.json")
    if not os.path.exists(meta_path):
        return None
    with open(
        meta_path,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)

#===========================================================
# MANAGE ACTIVE MODEL ASSIGNMENT
#===========================================================
def set_active_model(
    model_id
):

    registry = load_registry()

    previous_active_model = None

    # ========================================================
    # FIND CURRENT ACTIVE MODEL
    # ========================================================

    for model in registry:

        if model.get(
            "is_active"
        ):

            previous_active_model = (
                model["model_id"]
            )

            break
    
    # ========================================================
    # NO CHANGE REQUIRED
    # ========================================================

    if previous_active_model == model_id:

        return
        

    # ========================================================
    # UPDATE ACTIVE MODEL
    # ========================================================

    for model in registry:

        model["is_active"] = (

            model["model_id"]
            == model_id
        )

    save_json(

        MODEL_REGISTRY_PATH,

        registry
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    log_activity(

        event_type=
            "model_promoted",

        entity_type=
            "model",

        entity_id=
            model_id,

        message=
            (
                f"Promoted "
                f"{model_id} "
                f"to active model"
            ),

        metadata={

            "previous_active_model":
                previous_active_model,

            "new_active_model":
                model_id
        }
    )

#===========================================================
# GET ACTIVE MODEL
#===========================================================
def get_active_model():
    registry = load_registry()
    for model in registry:
        if model.get("is_active"):
            return model["model_id"]
    return None
