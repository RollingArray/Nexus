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
from shared.config.constants import MODEL_REGISTRY_PATH
from shared.config.storage import save_json


def load_registry():
    if not os.path.exists(MODEL_REGISTRY_PATH):
        return []
    with open(
        MODEL_REGISTRY_PATH,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)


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


def set_active_model(model_id):
    registry = load_registry()
    for model in registry:
        model["is_active"] = (model["model_id"] == model_id)
    save_json(MODEL_REGISTRY_PATH, registry)


def get_active_model():
    registry = load_registry()
    for model in registry:
        if model.get("is_active"):
            return model["model_id"]
    return None
