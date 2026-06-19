import numpy as np

from apps.training_studio.embeddings.minilm_embedder import (
    generate_embeddings
)
from shared.config.constants import LABELS

# ============================================================
# CONFUSION MATRIX BREAKDOWN
# ============================================================

def compute_confusion_breakdown(cm):
    """
    Expected confusion matrix format:

    [
        [NoTech→NoTech, NoTech→Tech],
        [Tech→NoTech,   Tech→Tech]
    ]
    """

    cm = np.array(cm)

    return {
        "correct_auto": int(cm[0][0]),
        "missed_auto": int(cm[0][1]),
        "wrong_auto": int(cm[1][0]),
        "correct_review": int(cm[1][1]),
        "total": int(cm.sum())
    }


# ============================================================
# RISK METRICS
# ============================================================

def compute_risk_metrics(cm):

    breakdown = compute_confusion_breakdown(cm)

    total = breakdown["total"]
    wrong_auto = breakdown["wrong_auto"]

    risk_pct = (
        (wrong_auto / total) * 100
        if total > 0 else 0
    )

    return {
        **breakdown,
        "risk_pct": round(risk_pct, 4)
    }


# ============================================================
# THRESHOLD ANALYSIS
# ============================================================

def compute_threshold_metrics(
    probs,
    y_test,
    pos_label,
    neg_label,
    thresholds=None
):
    """
    probs:
        Probability of POS_LABEL ("No Tech Data")

    Goal:
        Understand risk vs coverage tradeoff
    """

    if thresholds is None:
        thresholds = np.linspace(0.5, 0.95, 10)

    risk_list = []
    coverage_list = []

    for t in thresholds:

        # Auto-classified as No Tech
        mask = probs >= t

        if mask.sum() == 0:
            risk_list.append(0)
            coverage_list.append(0)
            continue

        selected = y_test[mask]

        # Wrong Auto:
        # Tech incorrectly classified as No Tech
        wrong_auto = (selected == neg_label).sum()

        total_selected = len(selected)

        risk = (
            wrong_auto / total_selected
            if total_selected > 0 else 0
        )

        coverage = mask.sum() / len(y_test)

        risk_list.append(risk)
        coverage_list.append(coverage)

    return {
        "thresholds": thresholds.tolist(),
        "risk": [round(r, 4) for r in risk_list],
        "coverage": [round(c, 4) for c in coverage_list]
    }


# ============================================================
# EXTERNAL VALIDATION
# ============================================================

def evaluate_on_validation_data(
    model,
    vectorizer,
    df,
    text_cols,
    target_col,
    feature_type="tfidf"
):
    """
    Runs inference on uploaded validation dataset.
    """

    # ========================================================
    # BUILD TEXT
    # ========================================================

    df["__text__"] = (
        df[text_cols]
        .fillna("")
        .astype(str)
        .agg(" ".join, axis=1)
    )

    X = df["__text__"]
    y_true = df[target_col]

    # ========================================================
    # FEATURE GENERATION
    # ========================================================

    if feature_type == "embedding":

        X_vec = generate_embeddings(
            X.tolist()
        )

    else:

        X_vec = vectorizer.transform(
            X
        )

    # ========================================================
    # PREDICTION
    # ========================================================

    preds = model.predict(X_vec)

    probs = model.predict_proba(X_vec)

    pos_index = list(
        model.classes_
    ).index(LABELS["POS"])

    pos_probs = probs[:, pos_index]

    return y_true, preds, probs
