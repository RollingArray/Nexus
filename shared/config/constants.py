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

BG_DIR = os.path.join(
    ASSETS_DIR,
    "bg"
)

# ============================================================
# USER
# ============================================================
USERS_DIR = os.path.join(
    PROJECT_ROOT,
    "storage",
    "users"
)

# ============================================================
# DOCUMENTATION
# ============================================================

DOCS_DIR = os.path.join(
    PROJECT_ROOT,
    "docs"
)

ROLES_DOCS_DIR = os.path.join(
    DOCS_DIR,
    "roles"
)

WORKFLOW_DOCS_DIR = os.path.join(
    DOCS_DIR,
    "workflow"
)

STUDIOS_DOCS_DIR = os.path.join(
    DOCS_DIR,
    "studios"
)

RELEASE_NOTES_DOCS_DIR = os.path.join(
    DOCS_DIR,
    "release_notes"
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
        "icon_delete.svg",
    
    # ========================================================
    # SECTIONS
    # ========================================================

    "icon_subsection":
        "icon_subsection.svg",
    
    "icon_section":
        "icon_section.svg",
    
    "icon_guideline":
        "icon_guideline.svg"
    
    
}

# ============================================================
# MATERIAL ICON REGISTRY
# ============================================================

MATERIAL_ICONS = {

    # ========================================================
    # MESSAGE TYPES
    # ========================================================

    "success":
        ":material/task_alt:",

    "warning":
        ":material/report_problem:",

    "error":
        ":material/error:",

    "info":
        ":material/tips_and_updates:",

    # ========================================================
    # COMMON ACTIONS
    # ========================================================

    "save":
        ":material/save:",

    "download":
        ":material/download:",

    "upload":
        ":material/upload_file:",

    "delete":
        ":material/delete:",

    "edit":
        ":material/edit:",

    "refresh":
        ":material/refresh:",

    "search":
        ":material/search:",

    "filter":
        ":material/filter_alt:",

    "settings":
        ":material/settings:",

    "history":
        ":material/history:",

    "compare":
        ":material/balance:",

    "preview":
        ":material/visibility:",

    "view":
        ":material/pageview:",

    "close":
        ":material/close:",

    "add":
        ":material/add_circle:",

    "remove":
        ":material/remove_circle:",

    "confirm":
        ":material/check_circle:",
    
    # ========================================================
    # TRAINING STUDIO
    # ========================================================

    "train":
        ":material/model_training:",

    "feature_engineering":
        ":material/schema:",

    "dataset":
        ":material/dataset:",

    "experiment":
        ":material/science:",

    # ========================================================
    # MODEL REGISTRY
    # ========================================================

    "model":
        ":material/model_training:",

    "registry":
        ":material/inventory_2:",

    "lineage":
        ":material/account_tree:",

    "metadata":
        ":material/badge:",

    "artifact":
        ":material/package_2:",

    # ========================================================
    # VALIDATION STUDIO
    # ========================================================

    "validation":
        ":material/fact_check:",

    "threshold":
        ":material/tune:",

    "risk":
        ":material/security:",

    "coverage":
        ":material/donut_large:",

    "confusion_matrix":
        ":material/grid_view:",

    "metrics":
        ":material/analytics:",

    "leaderboard":
        ":material/leaderboard:",

    # ========================================================
    # PREDICTION STUDIO
    # ========================================================

    "prediction":
        ":material/psychology:",

    "inference":
        ":material/bolt:",

    "review_queue":
        ":material/rate_review:",

    "auto_process":
        ":material/smart_toy:",

    # ========================================================
    # DEPLOYMENT
    # ========================================================

    "deploy":
        ":material/rocket_launch:",

    "production":
        ":material/publish:",

    "active":
        ":material/check_circle:",

    "inactive":
        ":material/pause_circle:",

    # ========================================================
    # GOVERNANCE
    # ========================================================

    "activity_log":
        ":material/history:",

    "audit":
        ":material/gavel:",

    "compliance":
        ":material/verified_user:",

    "traceability":
        ":material/timeline:",

    # ========================================================
    # FILES
    # ========================================================

    "csv":
        ":material/table_view:",

    "excel":
        ":material/grid_on:",

    "json":
        ":material/data_object:",

    "folder":
        ":material/folder:",

    # ========================================================
    # DASHBOARD
    # ========================================================

    "dashboard":
        ":material/dashboard:",

    "monitor":
        ":material/monitoring:",

    "report":
        ":material/assessment:",

    "trend":
        ":material/trending_up:",

    # ========================================================
    # FUTURE FEATURES
    # ========================================================

    "automl":
        ":material/auto_awesome:",

    "optimization":
        ":material/tune:",

    "agent":
        ":material/smart_toy:",

    "llm":
        ":material/psychology_alt:",

    "rag":
        ":material/hub:",

    # ========================================================
    # SUPPORT
    # ========================================================

    "help":
        ":material/help:",

    "documentation":
        ":material/menu_book:",

    "support":
        ":material/support_agent:"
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
USERS_PATH = "storage/users/users.json"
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

# ============================================================
# DOCUMENTATIONS
# ============================================================

# ============================================================
# DOCUMENT FILES
# ============================================================

GETTING_STARTED_DOC = os.path.join(
    DOCS_DIR,
    "getting_started.md"
)

WORKFLOW_DOCS = os.path.join(
    WORKFLOW_DOCS_DIR,
    "end_to_end_workflow.md"
)

FAQ_DOC = os.path.join(
    DOCS_DIR,
    "faq.md"
)

DOCUMENTATION_VERSION = "1.0.0"

# ============================================================
# RELEASE NOTES
# ============================================================

RELEASE_NOTES_DIR = os.path.join(
    DOCS_DIR,
    "release_notes"
)

RELEASE_NOTES_VERSIONS_DIR = os.path.join(
    RELEASE_NOTES_DIR,
    "versions"
)

# ============================================================
# USER
# ============================================================

SYSTEM_USER_ID = "USR_0001"

SYSTEM_USER_NAME = "SYSTEM"

USER_ID_PREFIX = (
    "USR"
)

USER_ID_KEY = (
    "datalense.user.id"
)

USER_ID_PADDING = (
    6
)

# ============================================================
# SESSION
# ============================================================

SESSION_ID_PREFIX = (
    "SES"
)

SESSION_ID_PADDING = (
    6
)