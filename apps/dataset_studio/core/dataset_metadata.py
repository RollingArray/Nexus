"""
Dataset Metadata Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Creates dataset metadata records
for registry persistence.

Responsibilities:
-----------------

"""

from datetime import datetime

# ============================================================
# CREATE DATASET RECORD
# ============================================================

def create_dataset_record(

    dataset_type,

    filename,

    path,

    row_count
):

    version = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )

    display_name = (
        f"{dataset_type}"
        f" (v{version})"
    )

    dataset_id = (
        "dataset_"
        + datetime.now().strftime(
            "%Y%m%d%H%M%S"
        )
    )

    return {
        "dataset_id":
            dataset_id,

        "name":
            dataset_type,

        "type":
            (
                "tech"
                if dataset_type == "Tech Data"
                else "nontech"
            ),

        "file_name":
            filename,

        "file_path":
            path,

        "rows":
            row_count,

        "version":
            version,

        "display_name":
            display_name,

        "created_at":
            datetime.now().isoformat(),
        
        "tags":
            [],

        "status":
            "active"
    }