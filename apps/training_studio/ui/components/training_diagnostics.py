import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.metrics import (
    render_metrics
)

from shared.ui.components.confusion_matrix import (
    render_confusion_matrix
)

from shared.ui.components.roc_curve import (
    render_roc_curve
)

from shared.ui.components.pr_curve import (
    render_pr_curve
)

from shared.ui.components.feature_importance import (
    render_feature_importance
)

from shared.ui.components.confidence_distribution import (
    render_confidence_distribution
)

from shared.ui.components.confidence_bands import (
    render_confidence_bands
)


# ============================================================
# TRAINING DIAGNOSTICS
# ============================================================

def render_training_diagnostics(
    results
):

    if not results:

        return

    render_metrics(
        results
    )

    # ========================================================
    # CLASSIFICATION DIAGNOSTICS
    # ========================================================
    with st.container(border=True):
        render_section_title(

            "⚙️ Classification Diagnostics",

            """
            Analyze prediction quality,
            classification behavior,
            and threshold-independent performance.
            """
        )

        render_confusion_matrix(
            results["confusion_matrix"]
        )

        render_roc_curve(
            results["plots"]["roc"]
        )

        render_pr_curve(
            results["plots"]["pr"]
        )

    # ========================================================
    # MODEL EXPLAINABILITY
    # ========================================================

    with st.container(border=True):
        render_section_title(

            "⚙️ Model Explainability",

            """
            Understand the most influential
            features contributing to model decisions.
            """
        )

        render_feature_importance(
            results["plots"]["features"]
        )

    # ========================================================
    # CONFIDENCE ANALYSIS
    # ========================================================

    with st.container(border=True):
        render_section_title(

            "⚙️ Confidence Analysis",

            """
            Review prediction confidence
            distribution and calibration behavior.
            """
        )

        render_confidence_distribution(
            results["plots"]["probabilities"]
        )

        render_confidence_bands(
            results["plots"]["confidence_bands"]
        )