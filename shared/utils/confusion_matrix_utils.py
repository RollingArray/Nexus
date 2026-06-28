"""
Confusion Matrix Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides reusable utilities
for building and filtering
confusion matrix results.
"""

import numpy as np
import pandas as pd


# ============================================================
# BUILD RESULTS
# ============================================================

def build_confusion_matrix_results(

    df: pd.DataFrame,

    y_true,

    preds,

    confidence,

    positive_label: str,

    negative_label: str

) -> pd.DataFrame:

    results = df.copy()

    results["Ground Truth"] = y_true

    results["Prediction"] = preds

    results["Confidence"] = (

        confidence * 100

    ).round(2)

    results["Outcome"] = np.select(

        [

            (
                (results["Ground Truth"] == positive_label)
                &
                (results["Prediction"] == positive_label)
            ),

            (
                (results["Ground Truth"] == positive_label)
                &
                (results["Prediction"] == negative_label)
            ),

            (
                (results["Ground Truth"] == negative_label)
                &
                (results["Prediction"] == positive_label)
            ),

            (
                (results["Ground Truth"] == negative_label)
                &
                (results["Prediction"] == negative_label)
            )

        ],

        [

            "correct_auto",

            "missed_auto",

            "wrong_auto",

            "correct_review"

        ]

    )

    return results


# ============================================================
# FILTER RESULTS
# ============================================================

def filter_confusion_matrix_results(

    df: pd.DataFrame,

    outcome: str

) -> pd.DataFrame:

    return (

        df[
            df["Outcome"] == outcome
        ]

        .reset_index(
            drop=True
        )

    )

# ============================================================
# SHOW RESULTS
# ============================================================

def show_confusion_matrix_results(

    selected_outcome: str,

    results_df

):

    if not selected_outcome:

        return

    from shared.ui.components.confusion_matrix_dialog import (
        render_confusion_matrix_dialog
    )

    filtered_df = filter_confusion_matrix_results(

        results_df,

        selected_outcome
    )

    render_confusion_matrix_dialog(

        title=(

            selected_outcome

            .replace(
                "_",
                " "
            )

            .title()

        ),

        description=(

            "Records matching the selected "
            "confusion matrix category."

        ),

        df=filtered_df
    )