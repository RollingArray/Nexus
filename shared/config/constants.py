"""
Global constants used across platform
"""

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

LABEL_ORDER = [LABELS["NEG"], LABELS["POS"]]

DATASET_METADATA_PATH = "storage/metadata/datasets.json"
MODEL_METADATA_PATH = "storage/metadata/models.json"

DATASET_STORAGE_PATH = "storage/datasets/"
MODEL_STORAGE_PATH = "storage/models/"
# NEW: Global model registry file
MODEL_REGISTRY_PATH = "storage/metadata/models.json"