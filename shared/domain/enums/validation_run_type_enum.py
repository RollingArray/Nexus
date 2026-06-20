"""
Validation Run Types Enum

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines supported validation
run categories within the
validation lifecycle.
"""

from enum import Enum

class ValidationRunTypeEnum(
    str,
    Enum
):

    VALIDATION = (
        "validation"
    )

    THRESHOLD_UPDATE = (
        "threshold_update"
    )