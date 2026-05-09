import streamlit as st

from shared.ui.components.section_title import (
    section_title
)


# ============================================================
# PREDICTION SUMMARY
# ============================================================

def render_prediction_summary(
    summary
):

    with st.container(border=True):

        section_title(
            "📊 Prediction Summary",
            "Operational runtime AI classification summary."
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
            "Predicted as No Tech Fields",
            summary["predicted_nontech"]
        )

        c3.metric(
            "Predicted as Tech Fields (Needs Review)",
            summary["predicted_tech"]
        )

        c4.metric(
            "Avg No Tech Confidence",
            f"{summary['avg_confidence']:.1f}%"
        )

        st.divider()

        # ====================================================
        # DEPLOYMENT INFO
        # ====================================================

        c1, c2, c3 = st.columns(3)

        c1.success(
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

        c3.info(
            f"""
            Runtime

            {summary['runtime_seconds']} sec
            """
        )

        # ====================================================
        # AUTOMATION COVERAGE
        # ====================================================

        automation_pct = (
            (
                summary["predicted_nontech"]
                / summary["total_records"]
            ) * 100
        )

        st.progress(
            automation_pct / 100
        )

        st.caption(
            f"""
            {automation_pct:.2f}% of records are predicted safe
            for automatic processing.
            """
        )

        # ====================================================
        # REVIEW LOAD
        # ====================================================

        review_pct = (
            (
                summary["predicted_tech"]
                / summary["total_records"]
            ) * 100
        )

        if review_pct <= 20:

            st.success(
                f"""
                Review Load: {review_pct:.2f}%

                Most records are eligible for automation.
                """
            )

        elif review_pct <= 40:

            st.warning(
                f"""
                Review Load: {review_pct:.2f}%

                Moderate number of records require review.
                """
            )

        else:

            st.error(
                f"""
                Review Load: {review_pct:.2f}%

                High manual review workload detected.
                """
            )