"""
Validation Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Coordinates model validation
workflows.

Responsibilities:
-----------------
- Execute validation
- Persist validation runs
- Manage deployment thresholds
- Return validation summary
"""

from apps.model_validation_studio.core.validation_engine import (
    compute_risk_metrics,
    compute_threshold_metrics,
)

from shared.config.constants import LABELS

# ============================================================
# THRESHOLD RECOMMENDATION
# ============================================================


def recommend_threshold(thresholds, risk, coverage, max_risk=0.01):
    """
    Finds safest threshold within acceptable risk.

    max_risk = acceptable Wrong Auto %
    Example:
        0.01 = 1%
    """

    for t, r, c in zip(thresholds, risk, coverage):

        if r <= max_risk:

            return {
                "threshold": round(t, 2),
                "risk_pct": round(r * 100, 2),
                "coverage_pct": round(c * 100, 2),
            }

    return {
        "threshold": None,
        "risk_pct": None,
        "coverage_pct": None,
        "message": "No threshold satisfies risk criteria",
    }


# ============================================================
# VALIDATE MODEL
# ============================================================


def validate_model(metadata, max_risk=0.01):
    """
    Runs validation analysis from metadata.

    Requires:
    metadata["diagnostics"]
    """

    diagnostics = metadata.get("diagnostics")

    if not diagnostics:
        return None

    # ========================================================
    # REQUIRED DATA
    # ========================================================

    cm = diagnostics.get("confusion_matrix")
    probs = diagnostics.get("probabilities")
    y_test = diagnostics.get("y_test")

    if cm is None:
        return None

    # ========================================================
    # RISK METRICS
    # ========================================================

    risk_metrics = compute_risk_metrics(cm)

    # ========================================================
    # THRESHOLD ANALYSIS
    # ========================================================

    threshold_analysis = None
    recommendation = None

    if probs is not None and y_test is not None:

        threshold_analysis = compute_threshold_metrics(
            probs=probs, y_test=y_test, pos_label=LABELS["POS"], neg_label=LABELS["NEG"]
        )

        recommendation = recommend_threshold(
            thresholds=threshold_analysis["thresholds"],
            risk=threshold_analysis["risk"],
            coverage=threshold_analysis["coverage"],
            max_risk=max_risk,
        )

    # ========================================================
    # RETURN
    # ========================================================

    return {
        # -------------------------
        # Validation Summary
        # -------------------------
        "summary": {
            "correct_auto": risk_metrics["correct_auto"],
            "wrong_auto": risk_metrics["wrong_auto"],
            "missed_auto": risk_metrics["missed_auto"],
            "correct_review": risk_metrics["correct_review"],
            "risk_pct": risk_metrics["risk_pct"],
        },
        # -------------------------
        # Threshold Analysis
        # -------------------------
        "threshold_analysis": threshold_analysis,
        # -------------------------
        # Recommendation
        # -------------------------
        "recommendation": recommendation,
    }
