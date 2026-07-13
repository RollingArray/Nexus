"""
Sensitivity Label

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines the Microsoft Purview
Sensitivity Labels recognized
by the app.
"""

from enum import Enum

from shared.domain.enums.sensitivity_action_enum import SensitivityAction

# ============================================================
# SENSITIVITY LABEL
# ============================================================


class SensitivityLabel(Enum):

    NO_TECH_DATA = (
        "{4447dd6a-a4a1-440b-a6a3-9124ef1ee017}",
        "NO TECH DATA",
        SensitivityAction.ALLOW,
    )

    UNSURE = (
        "{b87286b2-b9e8-4e9d-8e5a-7a265f6b6396}",
        "UNSURE",
        SensitivityAction.REJECT,
    )

    TECH_DATA = (
        "{5a89be8d-6015-4f54-9924-b30a1fef320d}",
        "TECH DATA",
        SensitivityAction.REJECT,
    )

    # ========================================================
    # INITIALIZE
    # ========================================================

    def __init__(self, label_id, display_name, action):

        self.label_id = label_id

        self.display_name = display_name

        self.action = action

    # ========================================================
    # FROM LABEL ID
    # ========================================================

    @classmethod
    def from_label_id(cls, label_id: str):

        for label in cls:

            if label.label_id == label_id:

                return label

        return None
