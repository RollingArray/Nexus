"""
Confusion Matrix Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides a reusable confusion
matrix visualization with
interactive record inspection
support across DataLense
studios.

Features:
---------
- Confusion matrix heatmap
- Risk-aware color coding
- Classification summary
- Interactive result selection
- Reusable across AI studios

"""

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from shared.config.constants import (
    LABEL_ORDER
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# CONFUSION MATRIX
# ============================================================

def render_confusion_matrix(

    cm,

    interactive: bool = False,

    key: str = "confusion_matrix"

):

    selected_outcome = None

    with st.container(border=True):

        render_section_title(

            "Confusion Matrix",

            """
            Shows how predictions compare with actual labels.
            Focus on minimizing Wrong Auto (risk) while
            maintaining automation.
            """
        )

        cm = np.array(
            cm
        )

        total = cm.sum()

        percent = (
            cm / total
        ) * 100

        cell_text = [

            [

                (
                    f"{cm[0][0]}"
                    f"<br>({percent[0][0]:.1f}%)"
                    f"<br>Safe Auto"
                ),

                (
                    f"{cm[0][1]}"
                    f"<br>({percent[0][1]:.1f}%)"
                    f"<br>Missed Auto"
                )
            ],

            [

                (
                    f"{cm[1][0]}"
                    f"<br>({percent[1][0]:.1f}%)"
                    f"<br>Wrong Auto"
                ),

                (
                    f"{cm[1][1]}"
                    f"<br>({percent[1][1]:.1f}%)"
                    f"<br>Correct Review"
                )
            ]
        ]

        color_map = np.array(

            [

                [1, 2],

                [3, 1]
            ]
        )

        colorscale = [

            [0.00, "#06a004"],
            [0.33, "#06a004"],

            [0.34, "#be9902"],
            [0.66, "#be9902"],

            [0.67, "#ce1905"],
            [1.00, "#ce1905"]
        ]

        fig = go.Figure(

            data=go.Heatmap(

                z=color_map,

                x=LABEL_ORDER,

                y=LABEL_ORDER,

                text=cell_text,

                texttemplate="%{text}",

                textfont={

                    "size": 14,

                    "color": "white"
                },

                colorscale=colorscale,

                showscale=False
            )
        )

        fig.update_layout(

            xaxis_title="Predicted →",

            yaxis_title="Actual ↓",

            template="plotly_dark",

            height=400
        )

        fig.update_yaxes(

            autorange="reversed"
        )

        st.plotly_chart(

            fig,

            use_container_width=True
        )

        # ====================================================
        # INSPECT RESULTS
        # ====================================================

        if interactive:

            st.divider()

            render_section_title(

                "Inspect Results",

                """
                Select a confusion matrix category
                to review the corresponding records.
                """
            )

            left_column, right_column = st.columns(
                2
            )

            with left_column:

                if st.button(

                    f"Safe Auto ({cm[0][0]})",

                    key=f"{key}_safe_auto",

                    use_container_width=True
                ):

                    selected_outcome = (
                        "correct_auto"
                    )

                if st.button(

                    f"Wrong Auto ({cm[1][0]})",

                    key=f"{key}_wrong_auto",

                    use_container_width=True
                ):

                    selected_outcome = (
                        "wrong_auto"
                    )

            with right_column:

                if st.button(

                    f"Missed Auto ({cm[0][1]})",

                    key=f"{key}_missed_auto",

                    use_container_width=True
                ):

                    selected_outcome = (
                        "missed_auto"
                    )

                if st.button(

                    f"Correct Review ({cm[1][1]})",

                    key=f"{key}_correct_review",

                    use_container_width=True
                ):

                    selected_outcome = (
                        "correct_review"
                    )

    return selected_outcome


# ============================================================
# RISK METRICS
# ============================================================

def extract_risk_metrics(

    cm

):

    cm = list(
        cm
    )

    correct_auto = (
        cm[0][0]
    )

    missed_auto = (
        cm[0][1]
    )

    wrong_auto = (
        cm[1][0]
    )

    correct_review = (
        cm[1][1]
    )

    total = sum(

        sum(row)

        for row in cm
    )

    return {

        "wrong_auto":
            wrong_auto,

        "missed_auto":
            missed_auto,

        "correct_auto":
            correct_auto,

        "correct_review":
            correct_review,

        "risk_pct":
            (
                (wrong_auto / total) * 100
                if total
                else 0
            )
    }