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

    rows = []

    for activity in activities:

        rows.append({

            "Timestamp":
                activity[
                    "timestamp"
                ],
            
            "User":
                activity.get(
                    "user",
                    "system"
                ),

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

    st.dataframe(

        pd.DataFrame(rows),

        use_container_width=True,

        hide_index=True
    )