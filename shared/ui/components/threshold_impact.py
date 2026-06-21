import streamlit as st
import plotly.graph_objects as go
import numpy as np

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# THRESHOLD IMPACT
# ============================================================

def render_threshold_impact(
    confidences,
    current_threshold
):

    with st.container(border=True):

        render_section_title(
            "⚙️ Threshold Impact",
            "Impact of deployment threshold on automation coverage."
        )

        thresholds = np.arange(
            0.01,
            1.01,
            0.05
        )

        automation_rates = []

        manual_review_rates = []

        total = len(confidences)

        for threshold in thresholds:

            auto_count = (
                np.array(confidences)
                >= threshold
            ).sum()

            review_count = (
                total - auto_count
            )

            automation_pct = (
                auto_count / total
            ) * 100

            review_pct = (
                review_count / total
            ) * 100

            automation_rates.append(
                automation_pct
            )

            manual_review_rates.append(
                review_pct
            )

        # ====================================================
        # PLOT
        # ====================================================

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                x=thresholds * 100,

                y=automation_rates,

                mode="lines+markers",

                name="Automation Coverage"
            )
        )

        fig.add_trace(

            go.Scatter(

                x=thresholds * 100,

                y=manual_review_rates,

                mode="lines+markers",

                name="Manual Review Load"
            )
        )

        # ====================================================
        # CURRENT THRESHOLD
        # ====================================================

        fig.add_vline(

            x=current_threshold * 100,

            line_dash="dash",

            annotation_text=(
                f"Current Threshold "
                f"({current_threshold:.2f})"
            )
        )

        fig.update_layout(

            template="plotly_dark",

            xaxis_title="Threshold (%)",

            yaxis_title=(
                "Automation Coverage (%)"
            ),

            height=400
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ====================================================
        # INSIGHT
        # ====================================================

        st.info(
            """
            Higher thresholds reduce automation coverage
            but increase manual review workload and improve
            operational safety.
            """,
            icon=MATERIAL_ICONS["info"]
        )