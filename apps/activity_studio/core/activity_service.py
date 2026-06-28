"""
Activity Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides access to platform
activity history.
"""

from shared.config.storage import (
    load_json
)

from shared.config.constants import (
    ACTIVITY_LOG_PATH
)

from shared.services.user_repository import (
    UserRepository
)

# ============================================================
# LOAD ACTIVITIES
# ============================================================

def load_activities():

    activities = load_json(
        ACTIVITY_LOG_PATH
    )

    repository = UserRepository()

    for activity in activities:

        user_id = activity.get("user")

        if not user_id:

            activity["user"] = "SYSTEM"

            continue

        user = repository.find_by_user_id(
            user_id
        )

        if user:

            activity["user_id"] = (
                user.user_id
            )

            activity["user"] = (
                user.display_name
            )

        else:

            activity["user"] = user_id

    return sorted(

        activities,

        key=lambda x:
            x["timestamp"],

        reverse=True
    )