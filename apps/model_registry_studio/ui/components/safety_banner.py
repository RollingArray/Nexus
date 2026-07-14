"""
Safety Banner

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays deployment safety
status and operational
recommendations.
"""

import streamlit as st

from shared.ui.components.section_title import render_section_title

from shared.ui.components.confusion_matrix import extract_risk_metrics

from shared.config.constants import APP_NAME, MATERIAL_ICONS

from shared.config.constants import MATERIAL_ICONS

# ============================================================
# MODEL SAFETY COMPARISON
# ============================================================


def render_safety_banner(model_a, model_b, meta_a, meta_b):

    if not meta_a or not meta_b:

        return

    # ========================================================
    # EXTRACT SAFETY METRICS
    # ========================================================

    cm_a = meta_a["diagnostics"]["confusion_matrix"]

    cm_b = meta_b["diagnostics"]["confusion_matrix"]

    risk_a = extract_risk_metrics(cm_a)

    risk_b = extract_risk_metrics(cm_b)

    # ========================================================
    # SECTION
    # ========================================================

    with st.container(border=True):

        render_section_title(
            "Model Safety Comparison",
            f"""
            Compare deployment risk based on incorrect
            automated classifications. Lower Wrong Auto
            values indicate safer operational behavior.
            Use this analysis to inform promotion decisions
            and production assignments across the {APP_NAME} platform.
            """,
        )

        # ====================================================
        # SAFETY METRICS
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                label=model_a,
                value=risk_a["wrong_auto"],
                delta=f"{risk_a['risk_pct']:.2f}% Risk",
            )

        with c2:

            st.metric(
                label=model_b,
                value=risk_b["wrong_auto"],
                delta=f"{risk_b['risk_pct']:.2f}% Risk",
            )

        st.divider()

        # ====================================================
        # SAFETY RECOMMENDATION
        # ====================================================

        if risk_a["wrong_auto"] < risk_b["wrong_auto"]:

            st.success(
                f"""
                Recommended Deployment Candidate:
                {model_a}

                This model presents lower operational
                automation risk and is currently the safer
                deployment option.
                """,
                icon=MATERIAL_ICONS["success"],
            )

        elif risk_b["wrong_auto"] < risk_a["wrong_auto"]:

            st.success(
                f"""
                Recommended Deployment Candidate:
                {model_b}

                This model presents lower operational
                automation risk and is currently the safer
                deployment option.
                """,
                icon=MATERIAL_ICONS["success"],
            )

        else:

            st.info(
                """
                Both models currently exhibit equivalent
                automation risk characteristics.
                """,
                icon=MATERIAL_ICONS["info"],
            )

        # ====================================================
        # TRADE-OFF ANALYSIS
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            st.info(
                f"""
                {model_a}

                Missed Auto:
                {risk_a['missed_auto']}
                """,
                icon=MATERIAL_ICONS["info"],
            )

        with c2:

            st.info(
                f"""
                {model_b}

                Missed Auto:
                {risk_b['missed_auto']}
                """,
                icon=MATERIAL_ICONS["info"],
            )

        st.info(
            """
            Missed Auto represents records that could
            have been automated but were routed for
            manual review instead.
            """,
            icon=MATERIAL_ICONS["info"],
        )
