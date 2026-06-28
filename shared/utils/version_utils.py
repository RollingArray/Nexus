"""
Version Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides standardized version generation
and formatting utilities for DataLense
artifacts.

Responsibilities:
-----------------
- Generate artifact versions
- Format versions for display
- Format versions for filenames

Design Principles:
------------------
- UUID identifies an artifact
- Version identifies a build
- Timestamps are stored separately in UTC
"""

from datetime import (
    datetime
)

from shared.domain.models.artifact_version_model import (
    ArtifactVersionModel
)

from shared.utils.datetime_utils import (
    utc_now
)

# ============================================================
# GENERATE VERSION
# ============================================================

def generate_version(

    timestamp: datetime

) -> str:

    return timestamp.strftime(

        "%Y%m%d.%H%M%S.%f"
    )

# ============================================================
# DISPLAY VERSION
# ============================================================

def format_display_version(

    version: str

) -> str:

    return f"v{version}"

# ============================================================
# FILENAME VERSION
# ============================================================

def format_filename_version(

    version: str

) -> str:

    return version.replace(

        ".",

        "_"
    )

# ============================================================
# CREATE ARTIFACT VERSION
# ============================================================

def create_artifact_version(

) -> ArtifactVersionModel:

    timestamp = utc_now()

    return ArtifactVersionModel(

        version=
            generate_version(
                timestamp
            ),

        created_at=
            timestamp.isoformat().replace(
                "+00:00",
                "Z"
            )
    )