import pandas as pd
import numpy as np

from shared.config.constants import (
    LABELS
)

from apps.training_studio.embeddings.minilm_embedder import (
    generate_embeddings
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
    threshold,
    feature_type="tfidf"
):

    # ========================================================
    # TEXT PREP
    # ========================================================

    combined_text = combine_text_columns(
        df,
        text_columns
    )

    # ========================================================
    # FEATURE GENERATION
    # ========================================================

    if feature_type == "embedding":

        X_vec = generate_embeddings(
            combined_text.tolist()
        )

    else:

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
# ROI / OPERATIONAL EFFICIENCY CALCULATIONS
# ============================================================

def calculate_roi(

    monthly_field_volume,

    review_queue_pct,

    avg_review_seconds,

    sme_hourly_rate,

    audit_sampling_pct,

    annual_inflation_pct
):

    # ========================================================
    # BASELINE MANUAL REVIEW
    # ========================================================

    baseline_total_seconds = (
        monthly_field_volume
        * avg_review_seconds
    )

    baseline_hours = (
        baseline_total_seconds / 3600
    )

    baseline_cost = (
        baseline_hours
        * sme_hourly_rate
    )

    # ========================================================
    # AUTO + REVIEW SPLIT
    # ========================================================

    review_pct = (
        review_queue_pct / 100
    )

    auto_pct = (
        1 - review_pct
    )

    # ========================================================
    # FIELD DISTRIBUTION
    # ========================================================

    auto_fields = (
        monthly_field_volume
        * auto_pct
    )

    review_fields = (
        monthly_field_volume
        * review_pct
    )

    # ========================================================
    # AUDIT SAMPLING
    # ========================================================

    audit_fields = (
        auto_fields
        * (audit_sampling_pct / 100)
    )

    # ========================================================
    # AI-ASSISTED REVIEW FIELDS
    # ========================================================

    assisted_review_fields = (
        review_fields
        + audit_fields
    )

    # ========================================================
    # AI-ASSISTED REVIEW EFFORT
    # ========================================================

    assisted_total_seconds = (
        assisted_review_fields
        * avg_review_seconds
    )

    assisted_hours = (
        assisted_total_seconds / 3600
    )

    assisted_cost = (
        assisted_hours
        * sme_hourly_rate
    )

    # ========================================================
    # MONTHLY + YEARLY SAVINGS
    # ========================================================

    hours_saved = (
        baseline_hours
        - assisted_hours
    )

    monthly_savings = (
        baseline_cost
        - assisted_cost
    )

    yearly_manual_cost = (
        baseline_cost
        * 12
    )

    yearly_ai_cost = (
        assisted_cost
        * 12
    )

    yearly_savings = (
        monthly_savings
        * 12
    )

    # ========================================================
    # INFLATION CONFIG
    # ========================================================

    inflation_multiplier = (
        1 + (annual_inflation_pct / 100)
    )

    # ========================================================
    # YEARLY COST PROJECTIONS
    # ========================================================

    yearly_manual_costs = []

    yearly_ai_costs = []

    current_manual_cost = yearly_manual_cost

    current_ai_cost = yearly_ai_cost

    for _ in range(5):

        yearly_manual_costs.append(
            round(current_manual_cost, 2)
        )

        yearly_ai_costs.append(
            round(current_ai_cost, 2)
        )

        current_manual_cost *= (
            inflation_multiplier
        )

        current_ai_cost *= (
            inflation_multiplier
        )

    # ========================================================
    # 5-YEAR TOTALS
    # ========================================================

    five_year_manual_cost = (
        sum(yearly_manual_costs)
    )

    five_year_ai_cost = (
        sum(yearly_ai_costs)
    )

    five_year_savings = (
        five_year_manual_cost
        - five_year_ai_cost
    )

    # ========================================================
    # REVIEW REDUCTION
    # ========================================================

    review_reduction_pct = (
        (
            hours_saved
            / baseline_hours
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

        "monthly_savings":
            round(monthly_savings, 2),

        "yearly_savings":
            round(yearly_savings, 2),

        "five_year_savings":
            round(five_year_savings, 2),

        "five_year_manual_cost":
            round(five_year_manual_cost, 2),

        "five_year_ai_cost":
            round(five_year_ai_cost, 2),

        "review_reduction_pct":
            round(review_reduction_pct, 2),

        "auto_fields":
            int(auto_fields),

        "review_fields":
            int(review_fields),

        "audit_fields":
            int(audit_fields),

        "assisted_review_fields":
            int(assisted_review_fields),

        "yearly_manual_costs":
            yearly_manual_costs,

        "yearly_ai_costs":
            yearly_ai_costs
    }
