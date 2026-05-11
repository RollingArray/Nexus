import streamlit as st
import plotly.graph_objects as go

from apps.model_prediction_studio.core.prediction_engine import (
    calculate_roi
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# OPERATIONAL EFFICIENCY SIMULATION
# ============================================================

def render_prediction_roi(
    summary
):

    with st.container(border=True):

        render_section_title(
            "💰 Operational Efficiency Simulation",
            "Estimate SME review workload reduction and operational savings."
        )

        # ====================================================
        # DEFAULT REVIEW %
        # ====================================================

        default_review_pct = round(

            (
                summary["predicted_tech"]
                / summary["total_records"]
            ) * 100,

            1
        )

        # ====================================================
        # INPUTS
        # ====================================================

        c1, c2, c3, c4, c5 = st.columns(5)

        with c1:

            avg_review_seconds = st.slider(
                "Review Time per Field (sec)",
                min_value=5,
                max_value=300,
                value=120,
                step=5
            )

        with c2:

            sme_hourly_rate = st.slider(
                "SME Hourly Rate ($)",
                min_value=10,
                max_value=250,
                value=50,
                step=5
            )

        with c3:

            monthly_field_volume = st.slider(
                "Estimated Monthly Fields",
                min_value=10000,
                max_value=1000000,
                value=10000,
                step=1000
            )

        with c4:

            review_queue_pct = st.slider(
                "Predicted Manual Review (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(default_review_pct),
                step=0.5
            )

        with c5:

            audit_sampling_pct = st.slider(
                "Audit Sampling (%)",
                min_value=0,
                max_value=25,
                value=5,
                step=1
            )

        st.caption(
            """
            Operational efficiency estimates are simulations
            based on AI prediction coverage,
            SME review effort assumptions,
            and governance audit sampling.
            """
        )

        # ====================================================
        # CALCULATE
        # ====================================================

        roi = calculate_roi(

            monthly_field_volume=monthly_field_volume,

            review_queue_pct=review_queue_pct,

            avg_review_seconds=avg_review_seconds,

            sme_hourly_rate=sme_hourly_rate,

            audit_sampling_pct=audit_sampling_pct
        )

        st.divider()

        # ====================================================
        # KPI CARDS
        # ====================================================

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "SME Hours Saved / Month",
            roi["hours_saved"]
        )

        c2.metric(
            "Estimated Monthly Savings",
            f"${roi['monthly_savings']:,.0f}"
        )

        c3.metric(
            "Estimated Yearly Savings",
            f"${roi['yearly_savings']:,.0f}"
        )

        c4.metric(
            "5-Year Efficiency Gain",
            f"${roi['five_year_savings']:,.0f}"
        )

        st.divider()

        # ====================================================
        # 5-YEAR COST COMPARISON
        # ====================================================

        st.markdown(
            "### 💵 5-Year Operational Cost Comparison"
        )

        manual_cost = roi["five_year_manual_cost"]

        datalense_cost = roi["five_year_ai_cost"]

        savings = roi["five_year_savings"]

        fig = go.Figure()

        # ====================================================
        # MANUAL COST
        # ====================================================

        fig.add_trace(
            go.Bar(

                y=["Classify Manually"],

                x=[manual_cost],

                orientation="h",

                text=[
                    f"${manual_cost:,.0f}"
                ],

                textposition="auto",

                name="Operational Cost"
            )
        )

        # ====================================================
        # DATALENSE COST
        # ====================================================

        fig.add_trace(
            go.Bar(

                y=["Using DataLense"],

                x=[datalense_cost],

                orientation="h",

                text=[
                    f"${datalense_cost:,.0f}"
                ],

                textposition="auto",

                name="Governed Review Cost",

                marker=dict(
                    color="yellow"
                )
            )
        )

        # ====================================================
        # SAVINGS GAP
        # ====================================================

        fig.add_trace(
            go.Bar(

                y=["Using DataLense"],

                x=[savings],

                orientation="h",

                text=[
                    f"Savings ${savings:,.0f}"
                ],

                textposition="inside",

                name="Cost Savings",

                marker=dict(
                    color="green"
                )
            )
        )

        fig.update_layout(

            barmode="stack",

            template="plotly_dark",

            xaxis_title="Estimated 5-Year Cost ($)",

            height=420,

            showlegend=True,

            font=dict(
                size=16
            ),

            xaxis=dict(
                title_font=dict(size=18),
                tickfont=dict(size=15)
            ),

            yaxis=dict(
                title_font=dict(size=18),
                tickfont=dict(size=16)
            ),

            legend=dict(
                font=dict(size=15)
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ====================================================
        # SAVINGS MESSAGE
        # ====================================================

        st.success(
            f"""
            Estimated 5-year operational efficiency gain:
            ${roi['five_year_savings']:,.0f}
            """
        )

        # ====================================================
        # OPERATIONAL BREAKDOWN
        # ====================================================

        st.markdown(
            "### 🧩 Operational Breakdown"
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.info(
            f"""
            Automated Fields

            {roi['auto_fields']:,}
            """
        )

        c2.info(
            f"""
            Review Queue Fields

            {roi['review_fields']:,}
            """
        )

        c3.info(
            f"""
            Audit Sampled Fields

            {roi['audit_fields']:,}
            """
        )

        c4.success(
            f"""
            Manual Review Reduction

            {roi['review_reduction_pct']}%
            """
        )

        st.caption(
            """
            Simulated operational savings are estimates
            based on configurable workload assumptions
            and AI-assisted review coverage.
            """
        )