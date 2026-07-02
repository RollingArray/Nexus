"""
Activity Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays platform activity history,
model lifecycle events, and audit logs.
Responsibilities:
-----------------
- Load activity logs
- Render activity table

"""

import streamlit as st

from apps.activity_studio.core.activity_service import (
    load_activities
)

from apps.activity_studio.ui.components.activity_table import (
    render_activity_table
)

from shared.config.constants import ICONS
from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from apps.activity_studio.ui.components.activity_details import (
    render_activity_details
)


# ============================================================
# ACTIVITY SCREEN
# ============================================================

def render_activity_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================
    render_page_header(

        title="Activity Log",

        description="""
        View platform activity,
        model lifecycle events,
        and audit history.
        """,

        icon_name=ICONS["logs"]
    )

    #============================================================
    # LOAD ACTIVITIES
    #============================================================

    activities = (
        load_activities()
    )

    #===========================================================
    # METRICS
    #===========================================================

    c1, c2, c3 = st.columns(3)

    c1.metric(

        "Total Events",

        len(activities)
    )

    c2.metric(

        "Models Trained",

        sum(

            1

            for activity

            in activities

            if (

                activity[
                    "event_type"
                ]

                ==

                "model_trained"
            )
        )
    )

    c3.metric(

        "Promotions",

        sum(

            1

            for activity

            in activities

            if (

                activity[
                    "event_type"
                ]

                ==

                "model_promoted"
            )
        )
    )

    # ============================================================
    # FILTERS
    # ============================================================

    event_types = sorted(

        list({

            activity[
                "event_type"
            ]

            for activity
            in activities
        })
    )

    users = sorted(

        list({

            activity.get(
                "user",
                "SYSTEM"
            )

            for activity
            in activities
        })
    )

    # ============================================================
    # FILTERS
    # ============================================================

    filter_col1, filter_col2 = (
        st.columns(2)
    )

    with filter_col1:

        selected_event = st.selectbox(

            "Event Type",

            ["All"] + event_types
        )

    users = sorted(

        list({

            activity.get(
                "user",
                "system"
            )

            for activity
            in activities
        })
    )

    with filter_col2:

        selected_user = st.selectbox(

            "User",

            ["All"] + users
        )

    if selected_event != "All":

        activities = [

            activity

            for activity

            in activities

            if (

                activity[
                    "event_type"
                ]

                ==

                selected_event
            )
        ]
    
    if selected_user != "All":

        activities = [

            activity

            for activity

            in activities

            if (

                activity.get(
                    "user",
                    "system"
                )

                ==

                selected_user
            )
        ]
        
    render_activity_table(
        activities
    )

    render_activity_details(
        activities
    )

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    if activities:
        render_page_footer()