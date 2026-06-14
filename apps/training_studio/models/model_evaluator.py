"""
Model Evaluator

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides common evaluation and
diagnostic generation for all
classification models.

Used By:
--------
- TF-IDF + Logistic Regression
- TF-IDF + Random Forest
- TF-IDF + XGBoost
"""

from sklearn.metrics import (

    accuracy_score,

    precision_score,

    recall_score,

    confusion_matrix,

    roc_curve,

    auc,

    precision_recall_curve
)

from shared.config.constants import (

    LABELS,

    LABEL_ORDER
)


# ============================================================
# LABELS
# ============================================================

POS_LABEL = LABELS["POS"]


# ============================================================
# EVALUATE MODEL
# ============================================================

def evaluate_model(

    model,

    X_test,

    y_test
):

    # ========================================================
    # PREDICTIONS
    # ========================================================

    predictions = (
        model.predict(X_test)
    )

    # ========================================================
    # XGBOOST LABEL DECODING
    # ========================================================

    if hasattr(
        model,
        "label_encoder_"
    ):

        predictions = (

            model.label_encoder_
            .inverse_transform(
                predictions
            )
        )

    probabilities = (
        model.predict_proba(X_test)
    )

    # ========================================================
    # POSITIVE CLASS INDEX
    # ========================================================

    if POS_LABEL in model.classes_:

        pos_index = (
            list(model.classes_)
            .index(POS_LABEL)
        )

    else:

        # XGBoost uses encoded classes
        pos_index = 1

    pos_probs = (
        probabilities[:, pos_index]
    )

    # ========================================================
    # METRICS
    # ========================================================

    accuracy = accuracy_score(

        y_test,

        predictions
    )

    precision = precision_score(

        y_test,

        predictions,

        pos_label=POS_LABEL,

        zero_division=0
    )

    recall = recall_score(

        y_test,

        predictions,

        pos_label=POS_LABEL,

        zero_division=0
    )

    cm = confusion_matrix(

        y_test,

        predictions,

        labels=LABEL_ORDER
    )

    # ========================================================
    # ROC
    # ========================================================

    y_binary = (
        y_test == POS_LABEL
    ).astype(int)

    fpr, tpr, _ = roc_curve(

        y_binary,

        pos_probs
    )

    roc_auc = auc(
        fpr,
        tpr
    )

    # ========================================================
    # PR CURVE
    # ========================================================

    precision_vals, recall_vals, _ = (

        precision_recall_curve(

            y_binary,

            pos_probs
        )
    )

    return {

        "accuracy":
            accuracy,

        "precision":
            precision,

        "recall":
            recall,

        "confusion_matrix":
            cm,

        "predictions":
            predictions,

        "probabilities":
            pos_probs,

        "roc":
            (
                fpr,
                tpr,
                roc_auc
            ),

        "pr":
            (
                precision_vals,
                recall_vals
            )
    }