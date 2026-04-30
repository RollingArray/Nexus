"""
Dataset management:
- versioning
- saving
- metadata tracking
"""

import os
from datetime import datetime

from shared.config.storage import load_json, save_json
from shared.config.constants import (
    DATASET_METADATA_PATH,
    DATASET_STORAGE_PATH
)


def register_dataset(file, df):
    metadata = load_json(DATASET_METADATA_PATH)

    dataset_name = file.name.replace(".xlsx", "")

    existing = [d for d in metadata if d["name"] == dataset_name]
    version = len(existing) + 1

    filename = f"{dataset_name}_v{version}.xlsx"
    path = os.path.join(DATASET_STORAGE_PATH, filename)

    os.makedirs(DATASET_STORAGE_PATH, exist_ok=True)
    df.to_excel(path, index=False)

    record = {
        "name": dataset_name,
        "version": version,
        "file_path": path,
        "rows": len(df),
        "created_at": datetime.now().isoformat()
    }

    metadata.append(record)
    save_json(DATASET_METADATA_PATH, metadata)

    return record


def get_datasets():
    return load_json(DATASET_METADATA_PATH)