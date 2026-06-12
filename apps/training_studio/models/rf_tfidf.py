"""
RF + TF-IDF Model Module

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides training and evaluation
for the TF-IDF + Random Forest
pipeline.
"""

from apps.training_studio.models.model_factory import (
    build_tfidf_vectorizer,
    build_random_forest
)

from apps.training_studio.models.model_evaluator import (
    evaluate_model
)

from apps.training_studio.models.model_diagnostics import (
    generate_diagnostics
)


# ============================================================
# TRAIN RF + TFIDF
# ============================================================

def train_rf_tfidf(

    X_train_text,

    X_test_text,

    y_train,

    params=None
):

    params = params or {}

    # ========================================================
    # VECTORIZER
    # ========================================================

    vectorizer = build_tfidf_vectorizer(
        params
    )

    X_train_vec = (
        vectorizer.fit_transform(
            X_train_text
        )
    )

    X_test_vec = (
        vectorizer.transform(
            X_test_text
        )
    )

    # ========================================================
    # MODEL
    # ========================================================

    model = build_random_forest(
        params
    )

    # ========================================================
    # TRAIN
    # ========================================================

    model.fit(

        X_train_vec,

        y_train
    )

    return (

        model,

        vectorizer,

        X_train_vec,

        X_test_vec
    )


# ============================================================
# EVALUATE + DIAGNOSTICS
# ============================================================

def fit_and_evaluate(

    model,

    vectorizer,

    X_train,

    X_test,

    y_train,

    y_test,

    params=None
):

    params = params or {}

    # ========================================================
    # EVALUATION
    # ========================================================

    evaluation = evaluate_model(

        model=model,

        X_test=X_test,

        y_test=y_test
    )

    # ========================================================
    # DIAGNOSTICS
    # ========================================================

    diagnostics = generate_diagnostics(

        model=model,

        vectorizer=vectorizer,

        y_test=y_test,

        pos_probs=evaluation[
            "probabilities"
        ]
    )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "accuracy":
            evaluation["accuracy"],

        "precision":
            evaluation["precision"],

        "recall":
            evaluation["recall"],

        "confusion_matrix":
            evaluation["confusion_matrix"],

        "plots": {

            "roc":
                evaluation["roc"],

            "pr":
                evaluation["pr"],

            "features":
                diagnostics["features"],

            "threshold_curve":
                diagnostics["threshold_curve"],

            "confidence_bands":
                diagnostics["confidence_bands"],

            "probabilities":
                evaluation["probabilities"],

            "y_test":
                y_test
        }
    }