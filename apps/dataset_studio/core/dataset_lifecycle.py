from shared.config.storage import (
    load_json,
    save_json
)

from shared.config.constants import (
    DATASET_METADATA_PATH
)


# ============================================================
# UPDATE DATASET STATUS
# ============================================================

def update_dataset_status(

    file_path,

    status
):

    metadata = load_json(
        DATASET_METADATA_PATH
    )

    for record in metadata:

        if record["file_path"] == file_path:

            record["status"] = status

            break

    save_json(

        DATASET_METADATA_PATH,

        metadata
    )


# ============================================================
# ARCHIVE
# ============================================================

def archive_dataset(
    file_path
):

    update_dataset_status(

        file_path,

        "archived"
    )


# ============================================================
# SOFT DELETE
# ============================================================

def soft_delete_dataset(
    file_path
):

    update_dataset_status(

        file_path,

        "deleted"
    )