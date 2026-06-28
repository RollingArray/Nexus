"""
Validation History Dialog

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays historical validation
executions for comparison
and audit purposes.
"""

import pandas as pd
import streamlit as st

from apps.model_validation_studio.core.validation_run_repository import (
    load_validation_runs
)

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.utils.datetime_utils import (
    format_local_datetime
)

@st.dialog(
    "Validation Run History",
    width="large"
)
def render_validation_history_dialog():

    runs = load_validation_runs()

    if not runs:

        st.info(
            "No validation runs available.",
            icon=MATERIAL_ICONS["info"]
        )

        return

    render_section_title(

        None, 
        """
        Review historical validation
        executions across all models.
        """
    )

    # ========================================================
    # DATAFRAME
    # ========================================================

    df = pd.DataFrame(
        runs
    )

    df_display = df.copy()

    # ========================================================
    # FORMAT TIMESTAMP
    # ========================================================

    if "timestamp" in df_display.columns:

        df_display["timestamp"] = (

            df_display["timestamp"]

            .apply(
                format_local_datetime
            )
        )
        
    # ========================================================
    # FRIENDLY COLUMN NAMES
    # ========================================================

    df_display = df_display.rename(

        columns={

            "timestamp":
                "Timestamp",

            "pipeline":
                "Pipeline",

            "model_id":
                "Model ID",

            "deployment_threshold":
                "Deployment Threshold",

            "coverage_pct":
                "Coverage (%)",

            "risk_pct":
                "Risk (%)",

            "accuracy":
                "Accuracy",

            "precision":
                "Precision",

            "recall":
                "Recall",

            "validation_rows":
                "Rows",

            "dataset_files":
                "Dataset Files"
        }
    )

    # ========================================================
    # FORMAT DATASET FILES
    # ========================================================

    if "Dataset Files" in df_display.columns:

        df_display["Dataset Files"] = (

            df_display["Dataset Files"]

            .apply(

                lambda x:

                    ", ".join(x)

                    if isinstance(
                        x,
                        list
                    )

                    else str(x)
            )
        )

    # ========================================================
    # FORMAT METRICS
    # ========================================================

    for col in [

        "Accuracy",

        "Precision",

        "Recall"
    ]:

        if col in df_display.columns:

            df_display[col] = (

                df_display[col] * 100
            ).round(2)

    # ========================================================
    # DISPLAY COLUMNS
    # ========================================================

    columns = [

        "Timestamp",

        "Pipeline",

        "Model ID",

        "Deployment Threshold",

        "Coverage (%)",

        "Risk (%)",

        "Accuracy",

        "Precision",

        "Recall",

        "Rows",

        "Dataset Files"
    ]

    columns = [

        col

        for col in columns

        if col in df_display.columns
    ]

    # ========================================================
    # DISPLAY
    # ========================================================

    st.metric(
        "Total Validation Runs",
        len(df_display)
    )
    
    st.dataframe(

        df_display[columns],

        use_container_width=True,

        hide_index=True
    )