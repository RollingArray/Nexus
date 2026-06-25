"""
Documentation Navigation Item Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents a navigation item
within Documentation Studio.
"""

from dataclasses import dataclass


# ============================================================
# DOCUMENTATION NAVIGATION ITEM
# ============================================================

@dataclass(
    frozen=True
)
class DocumentationNavigationItemModel:

    key: str

    title: str

    subtitle: str | None = None

    description: str | None = None

    badge: str | None = None

    icon: str | None = None