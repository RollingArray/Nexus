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


# ============================================================
# LOAD ACTIVITIES
# ============================================================

def load_activities():

    activities = load_json(
        ACTIVITY_LOG_PATH
    )

    return sorted(

        activities,

        key=lambda x:
            x["timestamp"],

        reverse=True
    )