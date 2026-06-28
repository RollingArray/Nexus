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
import uuid

from shared.utils.version_utils import format_display_version

# ============================================================
# CREATE DATASET RECORD
# ============================================================

def create_dataset_record(

    artifact,

    dataset_type,

    filename,

    path,

    row_count
):

    dataset_id = str(
        uuid.uuid4()
    )

    version = (
        artifact.version
    )

    display_name = (
        f"{dataset_type} "

        f"({format_display_version(artifact.version)})"
    )

    created_at = (
        artifact.created_at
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
            created_at,
        
        "tags":
            [],

        "status":
            "active"
    }