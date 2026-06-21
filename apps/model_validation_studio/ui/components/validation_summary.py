import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# VALIDATION SUMMARY
# ============================================================

def render_validation_summary(
    risk,
    coverage_pct
):

    with st.container(border=True):

        render_section_title(
            "⚙️ Safety Summary",
            "Wrong Auto = Actual Tech Data incorrectly auto-classified as No Tech Data."
        )

        # ====================================================
        # METRICS
        # ====================================================

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Wrong Auto",
            risk["wrong_auto"]
        )

        c2.metric(
            "Risk %",
            f"{risk['risk_pct']:.2f}%"
        )

        c3.metric(
            "Coverage %",
            f"{coverage_pct:.2f}%"
        )

        c4.metric(
            "Missed Auto",
            risk["missed_auto"]
        )

        # ====================================================
        # RISK INTERPRETATION
        # ====================================================

        risk_pct = risk["risk_pct"]

        if risk_pct == 0:

            st.success(
                "No Wrong Auto cases detected at current threshold.",
                icon=MATERIAL_ICONS["success"]
            )

        elif risk_pct <= 1:

            st.success(
                "Low operational risk detected.",
                icon=MATERIAL_ICONS["success"]
            )

        elif risk_pct <= 3:

            st.warning(
                "Moderate operational risk detected."
            )

        else:

            st.error(
                "High operational risk detected.",
                icon=MATERIAL_ICONS["error"]
            )
