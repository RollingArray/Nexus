"""
Sensitivity Label Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents a Microsoft Purview
Sensitivity Label detected from
an Office document.
"""

from dataclasses import dataclass


@dataclass
class SensitivityLabelModel:

    label_id: str

    name: str

    action: str
