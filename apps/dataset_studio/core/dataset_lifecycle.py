from shared.config.storage import (
    load_json,
    save_json
)

from shared.config.constants import (
    DATASET_METADATA_PATH
)

from shared.services.activity_logger import (
    log_activity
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

    updated_record = None

    for record in metadata:

        if record["file_path"] == file_path:

            record["status"] = status

            updated_record = record

            break

    save_json(

        DATASET_METADATA_PATH,

        metadata
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    if (

        updated_record

        and

        status == "deleted"
    ):

        log_activity(

            event_type=
                "dataset_deleted",

            entity_type=
                "dataset",

            entity_id=
                updated_record[
                    "dataset_id"
                ],

            message=
                (
                    f"Deleted "
                    f"{updated_record['display_name']}"
                ),

            metadata={

                "dataset_type":
                    updated_record.get(
                        "dataset_type"
                    ),

                "row_count":
                    updated_record.get(
                        "row_count"
                    ),

                "filename":
                    updated_record.get(
                        "filename"
                    ),

                "file_path":
                    file_path
            }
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