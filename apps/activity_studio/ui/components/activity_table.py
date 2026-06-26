"""
Activity Table

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays platform activity history,
model lifecycle events, and audit logs.

Responsibilities:
-----------------
- Render activity table

"""
import pandas as pd
import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.services.user_repository import (
    UserRepository
)



# ============================================================
# ACTIVITY TABLE
# ============================================================

def render_activity_table(
    activities
):

    if not activities:

        st.info(
            "No activity available.",
            icon=MATERIAL_ICONS["info"]
        )

        return

    # ========================================================
    # USER LOOKUP
    # ========================================================

    user_repository = (
        UserRepository()
    )
    
    users = (
        user_repository
            .get_display_name_lookup()
    )

    # ========================================================
    # TABLE DATA
    # ========================================================

    rows = []

    for activity in activities:

        user_id = activity.get(
            "user"
        )

        display_name = users.get(

            user_id,

            "System"
        )

        rows.append({

            "Timestamp":
                activity[
                    "timestamp"
                ],

            "User":
                display_name,

            "Event":
                activity[
                    "event_type"
                ],

            "Entity":
                activity[
                    "entity_type"
                ],

            "ID":
                activity[
                    "entity_id"
                ],

            "Message":
                activity[
                    "message"
                ]
        })

    # ========================================================
    # TABLE
    # ========================================================

    st.dataframe(

        pd.DataFrame(
            rows
        ),

        use_container_width=True,

        hide_index=True
    )