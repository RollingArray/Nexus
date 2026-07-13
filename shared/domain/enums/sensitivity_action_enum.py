"""
Sensitivity Action

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines the supported actions
associated with Microsoft
Purview Sensitivity Labels.
"""

from enum import Enum

# ============================================================
# SENSITIVITY ACTION
# ============================================================


class SensitivityAction(Enum):

    ALLOW = "allow"

    WARN = "warn"

    REJECT = "reject"
