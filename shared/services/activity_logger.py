"""
Activity Logger

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides centralized activity
tracking across the DataLense
platform.
"""

import os
from datetime import datetime
import uuid

from shared.config.storage import (
    load_json,
    save_json
)

from shared.config.constants import (
    ACTIVITY_LOG_PATH
)
from shared.services.user_context_service import UserContextService
from shared.utils.datetime_utils import (
    utc_timestamp
)

# ============================================================
# LOG ACTIVITY
# ============================================================

def log_activity(

    event_type,

    entity_type,

    entity_id,

    message,

    metadata=None,

    user="system"
):

    activities = load_json(
        ACTIVITY_LOG_PATH
    )

    metadata = (
        metadata or {}
    )

    user = (
        UserContextService()
        .get_current_user()
    )

    user_id = None
    if user:
        user_id = user.user_id 
    else: "SYSTEM"

    activities.append({

        "event_id":
            str(
                uuid.uuid4()
            ),
            
        "timestamp":
            utc_timestamp(),

        "event_type":
            event_type,

        "entity_type":
            entity_type,

        "entity_id":
            entity_id,

        "message":
            message,

        "user": user_id,

        "metadata":
            metadata
    })

    save_json(

        ACTIVITY_LOG_PATH,

        activities
    )