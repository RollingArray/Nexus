import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# PREDICTION SUMMARY
# ============================================================

def render_prediction_summary(
    summary
):

    with st.container(border=True):

        render_section_title(
            "📊 Prediction Summary"
        )

        st.caption(
            "Operational summary of runtime AI classification."
        )

        # ====================================================
        # METRICS
        # ====================================================

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Records",
            summary["total_records"]
        )

        c2.metric(
            "Auto Process",
            summary["auto_classified"]
        )

        c3.metric(
            "Needs Review",
            summary["review_required"]
        )

        c4.metric(
            "Avg Confidence",
            f"{summary['avg_confidence']:.2f}"
        )

        st.divider()

        # ====================================================
        # DEPLOYMENT INFO
        # ====================================================

        c1, c2 = st.columns(2)

        c1.info(
            f"""
            Active Model

            {summary['model_id']}
            """
        )

        c2.info(
            f"""
            Deployment Threshold

            {summary['threshold']:.2f}
            """
        )

        # ====================================================
        # AUTOMATION RATE
        # ====================================================

        automation_rate = (
            (
                summary["auto_classified"]
                / summary["total_records"]
            ) * 100
        )

        st.progress(
            automation_rate / 100
        )

        st.caption(
            f"""
            Automation Coverage:
            {automation_rate:.2f}%
            """
        )