import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.config.constants import (
    MATERIAL_ICONS
)


# ============================================================
# PREDICTION SUMMARY
# ============================================================

def render_prediction_summary(
    summary
):
    with st.container(border=True):

        render_section_title(
            "⚙️ Prediction Summary",
            "Operational runtime AI classification summary."
        )

        # ====================================================
        # EMPTY STATE
        # ====================================================
        if not summary:
            st.info(
                """
                No prediction results available.

                Select a dataset, configure text columns,
                and run predictions to view operational
                AI classification insights.
                """,
                icon=MATERIAL_ICONS["info"]
            )

            return
        # ====================================================
        # METRICS
        # ====================================================

        c1, c2, c3, c4, c5 = st.columns(5)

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

        c5.metric(
            "Results in",
            f"{summary['runtime_seconds']} sec"
        )

        st.divider()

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

        st.markdown(
            f"""
            #### {automation_pct:.2f}% of records are predicted safe for automatic processing.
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
                """,
                icon=MATERIAL_ICONS["success"]
            )

        elif review_pct <= 40:

            st.warning(
                f"""
                Review Load: {review_pct:.2f}%

                Moderate number of records require review.
                """,
                icon=MATERIAL_ICONS["warning"]
            )

        else:

            st.error(
                f"""
                Review Load: {review_pct:.2f}%

                High manual review workload detected.
                """,
                icon=MATERIAL_ICONS["error"]
            )