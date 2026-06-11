import streamlit as st
import plotly.graph_objects as go

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# OPERATIONAL COST TREND
# ============================================================

def render_operational_cost_trend(

    yearly_manual_costs,

    yearly_ai_costs
):

    with st.container(border=True):
        render_section_title(

            "⚙️ 5-Year Operational Expense Trend",

            """
            Inflation-adjusted operational cost projection
            comparing manual classification versus
            AI-assisted classification using DataLense.
            """
        )

        years = [
            "Year 1",
            "Year 2",
            "Year 3",
            "Year 4",
            "Year 5"
        ]

        fig = go.Figure()

        # ========================================================
        # MANUAL CLASSIFICATION
        # ========================================================

        fig.add_trace(

            go.Scatter(

                x=years,

                y=yearly_manual_costs,

                mode="lines+markers",

                name="Classify Manually",

                line=dict(
                    width=4
                ),

                marker=dict(
                    size=10
                )
            )
        )

        # ========================================================
        # DATALENSE
        # ========================================================

        fig.add_trace(

            go.Scatter(

                x=years,

                y=yearly_ai_costs,

                mode="lines+markers",

                name="Using DataLense",

                line=dict(
                    width=4
                ),

                marker=dict(
                    size=10
                )
            )
        )

        # ========================================================
        # LAYOUT
        # ========================================================

        fig.update_layout(

            template="plotly_dark",

            height=450,

            hovermode="x unified",

            xaxis_title="Operational Timeline",

            yaxis_title="Estimated Operational Cost ($)",

            font=dict(
                size=15
            ),

            xaxis=dict(
                title_font=dict(size=18),
                tickfont=dict(size=15)
            ),

            yaxis=dict(
                title_font=dict(size=18),
                tickfont=dict(size=15)
            ),

            legend=dict(
                font=dict(size=15)
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            """
            Year-over-year operational cost simulation
            adjusted using projected labor inflation assumptions.
            """
        )
