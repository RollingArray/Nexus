"""
Activity Details Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays detailed information about a specific activity.

Responsibilities:
-----------------
- Render activity details in a structured format

"""

import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.utils.datetime_utils import format_local_datetime

# ============================================================
# ACTIVITY METADATA DETAILS
# ============================================================

def render_activity_details(
    activities
):

    if not activities:

        return

    st.divider()

    st.subheader(
        "Activity Metadata Details"
    )

    activity_options = {}

    for activity in activities:

        label = (

            f"{format_local_datetime(activity['timestamp'])} | "

            f"{activity['event_type']} | "

            f"{activity['message']}"
        )

        activity_options[
            label
        ] = activity

    selected_label = st.selectbox(

        "Select Activity",

        list(
            activity_options.keys()
        )
    )

    selected_activity = (
        activity_options[
            selected_label
        ]
    )

    metadata = (

        selected_activity.get(
            "metadata",
            {}
        )
    )

    if metadata:

        st.json(
            metadata
        )

    else:

        st.info(
            "No metadata available",
            icon=MATERIAL_ICONS["info"]
        )