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
# VERSIONED FILENAME
# ============================================================

def generate_versioned_filename(
    dataset_name
):

    clean_name = (
        sanitize_dataset_name(
            dataset_name
        )
    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    return (
        f"{clean_name}"
        f"__v{timestamp}.xlsx"
    )