"""
Global constants used across platform
"""
import os

# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../"
    )
)

ASSETS_DIR = os.path.join(
    PROJECT_ROOT,
    "assets"
)

LOGOS_DIR = os.path.join(
    ASSETS_DIR,
    "logos"
)

ICONS_DIR = os.path.join(
    ASSETS_DIR,
    "icons"
)


# ============================================================
# APP METADATA
# ============================================================

APP_NAME = (
    "DataLense AI Platform"
)

APP_DESCRIPTION = (
    "Enterprise AI Data Classification Platform"
)

APP_VERSION = (
    "v1.0.0"
)

COPYRIGHT_TEXT = (
    "DataLense AI Platform © 2026 Collins Aerospace"
)


# ============================================================
# LOGOS
# ============================================================

APP_LOGO_PATH = os.path.join(
    LOGOS_DIR,
    "datalense_logo.svg"
)

ORG_LOGO_PATH = os.path.join(
    LOGOS_DIR,
    "org_logo.svg"
)

# ============================================================
# ICON REGISTRY
# ============================================================

ICONS = {

    # ========================================================
    # PLATFORM NAVIGATION
    # ========================================================

    "dataset_studio":
        "icon_dataset_studio.svg",

    "training_studio":
        "icon_training_studio.svg",

    "model_registry_studio":
        "icon_model_registry_studio.svg",

    "model_validation_studio":
        "icon_model_validation_studio.svg",

    "model_prediction_studio":
        "icon_model_prediction_studio.svg",

    # ========================================================
    # QUICK ACTIONS
    # ========================================================

    "docs":
        "icon_docs.svg",

    "support":
        "icon_support.svg",

    "logs":
        "icon_logs.svg",
    
    "preview":
        "icon_preview.svg",
    
    "delete":
        "icon_delete.svg"
}

# ============================================================
# REQUIRED COLUMNS
# ============================================================
REQUIRED_COLUMNS = [
    "Technical Field Name",
    "Business Friendly Term Name",
    "Definition",
    "Tag"
]

TEXT_COLUMNS = [
    "Technical Field Name",
    "Business Friendly Term Name",
    "Definition"
]

TEXT_FIELD_NAME = "text"
TARGET_COLUMN = "Tag"

LABELS = {
    "POS": "No Tech Data",
    "NEG": "Tech Data"
}
LABEL_ORDER = [LABELS["POS"], LABELS["NEG"]]

# ============================================================
# STORAGE PATHS
# ============================================================
DATASET_METADATA_PATH = "storage/metadata/datasets.json"
MODEL_METADATA_PATH = "storage/metadata/models.json"
ACTIVITY_LOG_PATH = "storage/metadata/activity_log.json"
TAG_CATALOG_PATH = "storage/metadata/tags.json"
DATASET_STORAGE_PATH = "storage/datasets/"
MODEL_STORAGE_PATH = "storage/models/"
VALIDATION_RUNS_PATH = "storage/validation_runs"

# NEW: Global model registry file
MODEL_REGISTRY_PATH = "storage/metadata/models.json"

# ============================================================
# DIALOGS
# ============================================================

DIALOG_DATASET_PREVIEW = (
    "dataset_preview"
)

DIALOG_DATASET_DELETE = (
    "dataset_delete"
)

DIALOG_DATASET_TAGS = (
    "dataset_tags"
)

DIALOG_MODEL_PROMOTE = (
    "model_promote"
)

DIALOG_MODEL_TAGS = (
    "model_tags"
)