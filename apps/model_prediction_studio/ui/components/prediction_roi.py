import streamlit as st
import plotly.graph_objects as go

from apps.model_prediction_studio.core.prediction_engine import (
    calculate_roi
)

from shared.ui.components.section_title import (
    section_title
)


# ============================================================
# ROI DASHBOARD
# ============================================================

def render_prediction_roi(
    summary
):

    with st.container(border=True):

        section_title(
            "💰 Operational ROI Simulation",
            "Estimate SME effort reduction and operational savings."
        )

        # ====================================================
        # USER INPUTS
        # ====================================================

        c1, c2, c3 = st.columns(3)

        with c1:

            avg_review_seconds = st.slider(
                "Avg SME Review Time per Field (sec)",
                min_value=5,
                max_value=120,
                value=30,
                step=5
            )

        with c2:

            sme_hourly_rate = st.slider(
                "SME Hourly Cost ($)",
                min_value=10,
                max_value=250,
                value=75,
                step=5
            )

        with c3:

            monthly_volume = st.slider(
                "Monthly Batch Volume",
                min_value=1,
                max_value=500,
                value=20,
                step=1
            )

        # ====================================================
        # CALCULATE ROI
        # ====================================================

        roi = calculate_roi(

            total_records=summary["total_records"],

            predicted_nontech=summary["predicted_nontech"],

            predicted_tech=summary["predicted_tech"],

            avg_review_seconds=avg_review_seconds,

            sme_hourly_rate=sme_hourly_rate,

            monthly_volume=monthly_volume
        )

        st.divider()

        # ====================================================
        # KPI CARDS
        # ====================================================

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "SME Hours Saved",
            roi["hours_saved"]
        )

        c2.metric(
            "Savings per Batch",
            f"${roi['savings_per_batch']:,.0f}"
        )

        c3.metric(
            "Estimated Monthly Savings",
            f"${roi['monthly_savings']:,.0f}"
        )

        c4.metric(
            "Estimated Yearly Savings",
            f"${roi['yearly_savings']:,.0f}"
        )

        st.divider()

        # ====================================================
        # WORKLOAD REDUCTION
        # ====================================================

        st.markdown(
            "### 📉 Manual Review Reduction"
        )

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=[
                    "Without AI",
                    "With AI"
                ],
                y=[
                    roi["baseline_hours"],
                    roi["assisted_hours"]
                ],
                name="SME Review Hours"
            )
        )

        fig.update_layout(
            template="plotly_dark",
            yaxis_title="Hours",
            height=400
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ====================================================
        # REVIEW REDUCTION
        # ====================================================

        st.success(
            f"""
            AI-assisted classification reduces
            manual review workload by
            {roi['review_reduction_pct']}%.
            """
        )

        st.caption(
            """
            Savings are estimated based on
            SME review time, hourly cost,
            and monthly processing volume.
            """
        )