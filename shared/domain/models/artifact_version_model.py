"""
Artifact Version Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents the version and creation
timestamp for a platform artifact.

Responsibilities:
-----------------
- Hold generated version
- Hold UTC creation timestamp

Design Principles:
------------------
- Artifact identity is a UUID
- Version identifies a build
- Creation timestamp is stored in UTC
"""

from dataclasses import dataclass

# ============================================================
# ARTIFACT VERSION
# ============================================================


@dataclass(frozen=True)
class ArtifactVersionModel:

    version: str

    created_at: str
