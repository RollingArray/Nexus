import streamlit as st
import plotly.graph_objects as go

from apps.model_prediction_studio.core.prediction_engine import (
    calculate_roi
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.operational_cost_trend import (
    render_operational_cost_trend
)

from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# OPERATIONAL EFFICIENCY SIMULATION
# ============================================================

def render_prediction_roi(
    summary
):

    with st.container(border=True):

        # ====================================================
        # SECTION HEADER
        # ====================================================

        render_section_title(
            "⚙️ Operational Efficiency Simulation",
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
        # INPUTS - ROW 1
        # ====================================================

        r1c1, r1c2 = st.columns(2)

        with r1c1:

            avg_review_seconds = st.slider(
                "Review Time per Field (sec)",
                min_value=5,
                max_value=300,
                value=120,
                step=5
            )

        with r1c2:

            sme_hourly_rate = st.slider(
                "SME Hourly Rate ($)",
                min_value=10,
                max_value=250,
                value=50,
                step=5
            )

        # ====================================================
        # INPUTS - ROW 2
        # ====================================================

        r2c1, r2c2 = st.columns(2)

        with r2c1:

            monthly_field_volume = st.slider(
                "Estimated Monthly Fields",
                min_value=10000,
                max_value=1000000,
                value=100000,
                step=10000
            )

        with r2c2:

            review_queue_pct = st.slider(
                "Predicted Manual Review (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(default_review_pct),
                step=0.5
            )

        # ====================================================
        # INPUTS - ROW 3
        # ====================================================

        r3c1, r3c2 = st.columns(2)

        with r3c1:

            audit_sampling_pct = st.slider(
                "Audit Sampling (%)",
                min_value=0,
                max_value=25,
                value=5,
                step=1
            )

        with r3c2:

            annual_inflation_pct = st.slider(
                "Annual Labor Inflation (%)",
                min_value=0,
                max_value=15,
                value=5,
                step=1
            )

        st.caption(
            """
            Operational efficiency estimates are simulations
            based on AI prediction coverage,
            SME review effort assumptions,
            governance audit sampling,
            and projected labor inflation.
            """
        )

        # ====================================================
        # CALCULATE ROI
        # ====================================================

        roi = calculate_roi(

            monthly_field_volume=monthly_field_volume,

            review_queue_pct=review_queue_pct,

            avg_review_seconds=avg_review_seconds,

            sme_hourly_rate=sme_hourly_rate,

            audit_sampling_pct=audit_sampling_pct,

            annual_inflation_pct=annual_inflation_pct
        )

        st.divider()

        # ====================================================
        # KPI CARDS
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                "SME Hours Saved / Month",
                roi["hours_saved"]
            )

            st.metric(
                "Estimated Monthly Savings",
                f"${roi['monthly_savings']:,.0f}"
            )

        with c2:

            st.metric(
                "Estimated Yearly Savings",
                f"${roi['yearly_savings']:,.0f}"
            )

            st.metric(
                "Projected 5-Year Operational Savings",
                f"${roi['five_year_savings']:,.0f}"
            )

        st.divider()

        # ====================================================
        # 5-YEAR COST COMPARISON
        # ====================================================

        render_section_title(
            "⚙️ 5-Year Operational Cost Comparison",
            """
            Inflation-adjusted operational cost comparison
            between fully manual classification and
            AI-assisted processing using DataLense.
            """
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

                textposition="inside",

                name="Governed Review Cost",

                marker=dict(
                    color="#3B82F6"
                )
            )
        )

        # ====================================================
        # SAVINGS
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
                    color="#10B981"
                )
            )
        )

        # ====================================================
        # LAYOUT
        # ====================================================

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
        # TREND CHART
        # ====================================================

        render_operational_cost_trend(

            yearly_manual_costs=roi["yearly_manual_costs"],

            yearly_ai_costs=roi["yearly_ai_costs"]
        )

        # ====================================================
        # SAVINGS MESSAGE
        # ====================================================

        st.success(
            f"""
            Estimated inflation-adjusted 5-year
            operational savings using DataLense:

            ${roi['five_year_savings']:,.0f}
            """,
            icon=MATERIAL_ICONS["success"]
        )

        # ====================================================
        # OPERATIONAL BREAKDOWN
        # ====================================================

        render_section_title(
            "⚙️ Operational Breakdown",
            "Operational review distribution and AI-assisted workload analysis."
        )

        b1, b2 = st.columns(2)

        with b1:

            st.info(
                f"""
                Automated Fields

                {roi['auto_fields']:,}
                """,
                icon=MATERIAL_ICONS["info"]
            )

            st.info(
                f"""
                Review Queue Fields

                {roi['review_fields']:,}
                """,
                icon=MATERIAL_ICONS["info"]
            )

        with b2:

            st.info(
                f"""
                Audit Sampled Fields

                {roi['audit_fields']:,}
                """,
                icon=MATERIAL_ICONS["info"]
            )

            st.success(
                f"""
                Manual Review Reduction

                {roi['review_reduction_pct']}%
                """,
                icon=MATERIAL_ICONS["success"]
            )

        st.caption(
            """
            Simulated operational savings are estimates
            based on configurable workload assumptions,
            governance controls,
            AI-assisted review coverage,
            and projected labor inflation.
            """
        )
