"""
User Role Type Enumeration

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines supported DataLense
user personas used by the
Documentation Studio.
"""

from enum import Enum


# ============================================================
# USER ROLE TYPE ENUM
# ============================================================

class UserRoleTypeEnum(
    str,
    Enum
):

    DATA_STEWARD = (
        "Data Steward"
    )

    BUSINESS_ANALYST = (
        "Business Analyst"
    )

    METADATA_TEAM = (
        "Metadata Team"
    )

    SME = (
        "Subject Matter Expert"
    )

    GOVERNANCE_TEAM = (
        "Governance Team"
    )

    ML_ENGINEER = (
        "ML Engineer"
    )