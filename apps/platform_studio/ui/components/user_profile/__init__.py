"""
User Profile Components
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides the UI components used to display authenticated user profile information.

Responsibilities:
-----------------
- Expose the user profile UI component package
"""

from apps.platform_studio.ui.components.user_profile.profile_dialog import (
    show_profile_dialog,
)

__all__ = ["show_profile_dialog"]
