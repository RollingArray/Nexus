"""
Documentation Section Type Enumeration

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines supported sections
within Documentation Studio.
"""

from enum import Enum


# ============================================================
# DOCUMENTATION SECTION TYPE ENUM
# ============================================================

class DocumentationSectionTypeEnum(
    str,
    Enum
):

    GETTING_STARTED = (
        "Getting Started"
    )

    USER_ROLES = (
        "Choose Your Role"
    )

    END_TO_END_WORKFLOW = (
        "End-to-End Workflow"
    )

    STUDIO_GUIDES = (
        "Studio Guides"
    )

    FAQ = (
        "FAQ"
    )

    WHATS_NEW = (
        "What's New"
    )