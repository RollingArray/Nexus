"""
Tag Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides reusable utilities for
managing tag-related operations
across the DataLense platform.

Features:
---------
- Activity logging for tag operations
- Shared tag management helpers
- Platform-wide reusable utilities

"""

from shared.services.activity_logger import log_activity

# ============================================================
# LOG TAG ACTIVITY
# ============================================================

def log_tag_activity(

    action: str,

    entity_type: str,

    entity_id: str,

    entity_name: str,

    tags: list[str]

):

    if not tags:

        return

    log_activity(

        event_type=
            f"{entity_type}_tags_{action}",

        entity_type=
            entity_type,

        entity_id=
            entity_id,

        message=
            (
                f"{action.title()} tags "
                f"for {entity_name}"
            ),

        metadata={

            "tags":
                sorted(tags)
        }
    )