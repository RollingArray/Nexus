"""
Dataset Naming Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides dataset naming,
sanitization and versioning helpers.
"""

import re

from datetime import datetime

from shared.utils.version_utils import (
    format_filename_version
)

# ============================================================
# SANITIZE NAME
# ============================================================

def sanitize_dataset_name(
    name
):

    name = (
        name
        .lower()
        .replace(
            " ",
            "_"
        )
    )

    return re.sub(
        r"[^a-z0-9_]",
        "",
        name
    )




# ============================================================
# GENERATE VERSIONED FILENAME
# ============================================================

def generate_versioned_filename(

    dataset_type,

    version

):

    filename_version = format_filename_version(

        version
    )

    dataset_name = (

        dataset_type

        .lower()

        .replace(" ", "_")
    )

    return (

        f"{dataset_name}"

        f"__v{filename_version}.xlsx"
    )