import pandas as pd
import numpy as np

from shared.config.constants import (
    LABELS
)

# ============================================================
# COMBINE TEXT
# ============================================================

def combine_text_columns(
    df,
    text_columns
):

    return (
        df[text_columns]
        .fillna("")
        .astype(str)
        .agg(" ".join, axis=1)
    )


# ============================================================
# APPLY THRESHOLD
# ============================================================

def apply_threshold(
    probabilities,
    threshold
):

    predictions = np.where(
        probabilities >= threshold,
        LABELS["POS"],
        LABELS["NEG"]
    )

    return predictions


# ============================================================
# MAP OPERATIONAL ACTIONS
# ============================================================

def map_actions(
    predictions
):

    return np.where(
        predictions == LABELS["POS"],
        "Auto Process",
        "Needs Review"
    )


# ============================================================
# RUN PREDICTIONS
# ============================================================

def run_predictions(
    model,
    vectorizer,
    df,
    text_columns,
    threshold
):

    # ========================================================
    # TEXT PREP
    # ========================================================

    combined_text = combine_text_columns(
        df,
        text_columns
    )

    # ========================================================
    # VECTORIZE
    # ========================================================

    X_vec = vectorizer.transform(
        combined_text
    )

    # ========================================================
    # PREDICT PROBABILITIES
    # ========================================================

    probs = model.predict_proba(
        X_vec
    )

    # ========================================================
    # POSITIVE CLASS INDEX
    # ========================================================

    pos_index = list(
        model.classes_
    ).index(LABELS["POS"])

    pos_probs = probs[:, pos_index]

    # ========================================================
    # APPLY THRESHOLD
    # ========================================================

    predictions = apply_threshold(
        probabilities=pos_probs,
        threshold=threshold
    )

    # ========================================================
    # ACTIONS
    # ========================================================

    actions = map_actions(
        predictions
    )

    # ========================================================
    # RESULT DATAFRAME
    # ========================================================

    result_df = df.copy()

    result_df["Prediction"] = predictions

    result_df["Confidence"] = (
        np.round(pos_probs, 4)
    )

    result_df["Action"] = actions

    # ========================================================
    # SORT
    # ========================================================

    result_df = result_df.sort_values(
        by="Confidence",
        ascending=False
    ).reset_index(drop=True)

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "results":
            result_df,

        "probabilities":
            pos_probs,

        "predictions":
            predictions
    }

# ============================================================
# ROI CALCULATIONS
# ============================================================

def calculate_roi(
    total_records,
    predicted_nontech,
    predicted_tech,
    avg_review_seconds,
    sme_hourly_rate,
    monthly_volume
):

    # ========================================================
    # BASELINE REVIEW EFFORT
    # ========================================================

    baseline_total_seconds = (
        total_records
        * avg_review_seconds
    )

    baseline_hours = (
        baseline_total_seconds / 3600
    )

    # ========================================================
    # AI-ASSISTED REVIEW EFFORT
    # ========================================================

    assisted_total_seconds = (
        predicted_tech
        * avg_review_seconds
    )

    assisted_hours = (
        assisted_total_seconds / 3600
    )

    # ========================================================
    # HOURS SAVED
    # ========================================================

    hours_saved = (
        baseline_hours
        - assisted_hours
    )

    # ========================================================
    # SAVINGS
    # ========================================================

    savings_per_batch = (
        hours_saved
        * sme_hourly_rate
    )

    monthly_savings = (
        savings_per_batch
        * monthly_volume
    )

    yearly_savings = (
        monthly_savings
        * 12
    )

    # ========================================================
    # REVIEW REDUCTION
    # ========================================================

    review_reduction_pct = (
        (
            predicted_nontech
            / total_records
        ) * 100
    )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "baseline_hours":
            round(baseline_hours, 2),

        "assisted_hours":
            round(assisted_hours, 2),

        "hours_saved":
            round(hours_saved, 2),

        "savings_per_batch":
            round(savings_per_batch, 2),

        "monthly_savings":
            round(monthly_savings, 2),

        "yearly_savings":
            round(yearly_savings, 2),

        "review_reduction_pct":
            round(review_reduction_pct, 2)
    }