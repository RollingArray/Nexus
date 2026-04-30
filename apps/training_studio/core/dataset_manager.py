"""
Dataset management:
- versioning
- saving
- metadata tracking
"""

import os
from datetime import datetime
from datetime import datetime
import re

from shared.config.storage import load_json, save_json
from shared.config.constants import (
    DATASET_METADATA_PATH,
    DATASET_STORAGE_PATH
)



def sanitize_name(name: str) -> str:
    """
    Cleans dataset name for safe file usage
    """
    name = name.lower().replace(" ", "_")
    return re.sub(r"[^a-z0-9_]", "", name)


def generate_versioned_filename(dataset_name: str) -> str:
    """
    Generates timestamp-based versioned filename
    """
    clean_name = sanitize_name(dataset_name)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    return f"{clean_name}__v{timestamp}.xlsx"

def register_dataset(file, df):
    metadata = load_json(DATASET_METADATA_PATH)

    dataset_name = file.name.replace(".xlsx", "")

    filename = generate_versioned_filename(dataset_name)
    path = os.path.join(DATASET_STORAGE_PATH, filename)

    os.makedirs(DATASET_STORAGE_PATH, exist_ok=True)
    df.to_excel(path, index=False)

    record = {
        "name": dataset_name,
        "file_name": filename,
        "file_path": path,
        "rows": len(df),
        "created_at": datetime.now().isoformat(),
        "status": "active"
    }

    metadata.append(record)
    save_json(DATASET_METADATA_PATH, metadata)

    return record


def get_datasets():
    return load_json(DATASET_METADATA_PATH)