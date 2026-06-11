import numpy as np

from shared.config.constants import (
    LABELS
)


# ============================================================
# LABELS
# ============================================================

POS_LABEL = LABELS["POS"]


# ============================================================
# FEATURE IMPORTANCE
# ============================================================

def generate_feature_importance(

    model,

    vectorizer,

    top_n=15
):

    feature_names = (
        vectorizer.get_feature_names_out()
    )

    coefficients = (
        model.coef_[0]
    )

    top_positive = (
        np.argsort(coefficients)[-top_n:]
    )

    top_negative = (
        np.argsort(coefficients)[:top_n]
    )

    return {

        "drives_nontech": [

            (
                feature_names[i],
                round(coefficients[i], 4)
            )

            for i in top_positive[::-1]
        ],

        "drives_tech": [

            (
                feature_names[i],
                round(coefficients[i], 4)
            )

            for i in top_negative
        ]
    }


# ============================================================
# THRESHOLD ANALYSIS
# ============================================================

def generate_threshold_analysis(

    y_test,

    pos_probs
):

    thresholds = np.linspace(
        0.5,
        0.9,
        8
    )

    coverage = []

    precision_values = []

    for threshold in thresholds:

        mask = (
            pos_probs >= threshold
        )

        if mask.sum() == 0:

            coverage.append(0)

            precision_values.append(0)

            continue

        selected = y_test[mask]

        precision_score = (
            selected == POS_LABEL
        ).mean()

        coverage_score = (
            mask.sum()
            / len(y_test)
        )

        coverage.append(
            coverage_score
        )

        precision_values.append(
            precision_score
        )

    return (

        thresholds,

        coverage,

        precision_values
    )


# ============================================================
# CONFIDENCE BANDS
# ============================================================

def generate_confidence_bands(
    pos_probs
):

    return {

        ">0.85":
            int(
                (pos_probs > 0.85).sum()
            ),

        "0.6–0.85":
            int(
                (
                    (pos_probs >= 0.6)
                    &
                    (pos_probs <= 0.85)
                ).sum()
            ),

        "<0.6":
            int(
                (pos_probs < 0.6).sum()
            )
    }


# ============================================================
# DIAGNOSTICS
# ============================================================

def generate_diagnostics(

    model,

    vectorizer,

    y_test,

    pos_probs
):

    return {

        "features":
            generate_feature_importance(
                model,
                vectorizer
            ),

        "threshold_curve":
            generate_threshold_analysis(
                y_test,
                pos_probs
            ),

        "confidence_bands":
            generate_confidence_bands(
                pos_probs
            )
    }