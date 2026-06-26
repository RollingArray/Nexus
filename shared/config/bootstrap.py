# ============================================================
# Bootstrap Module
# Ensures required folders and metadata files exist
# ============================================================

import os
import json


# -------------------------
# CONFIG
# -------------------------
BASE_STORAGE_PATH = "storage"

FOLDERS = [
    "storage/metadata",
    "storage/models",
    "storage/datasets",
    "storage/validation_runs",
    "storage/users",
]

FILES = {
    "storage/metadata/datasets.json": [],
    "storage/metadata/models.json": [],
    "storage/metadata/activity_log.json": [],
    "storage/metadata/tags.json": [],
    "storage/users/users.json": []
}


# ============================================================
# CREATE FOLDERS
# ============================================================

def ensure_folders():
    for folder in FOLDERS:
        os.makedirs(folder, exist_ok=True)


# ============================================================
# CREATE FILES
# ============================================================

def ensure_files():
    for file_path, default_content in FILES.items():
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump(default_content, f, indent=4)


# ============================================================
# RUN BOOTSTRAP
# ============================================================

def bootstrap():
    ensure_folders()
    ensure_files()