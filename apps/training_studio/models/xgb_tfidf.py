"""
XGBoost + TF-IDF Model Module

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides training and evaluation
for the TF-IDF + XGBoost
pipeline.
"""

from sklearn.preprocessing import (
    LabelEncoder
)

from apps.training_studio.models.model_factory import (
    build_tfidf_vectorizer,
    build_xgboost
)

from apps.training_studio.models.model_evaluator import (
    evaluate_model
)

from apps.training_studio.models.model_diagnostics import (
    generate_diagnostics
)

# ============================================================
# TRAIN XGBOOST + TFIDF
# ============================================================

def train_xgb_tfidf(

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
    # LABEL ENCODING
    # ========================================================

    label_encoder = (
        LabelEncoder()
    )

    y_train_encoded = (
        label_encoder.fit_transform(
            y_train
        )
    )

    # ========================================================
    # MODEL
    # ========================================================

    model = build_xgboost(
        params
    )


    # ========================================================
    # TRAIN
    # ========================================================

    model.fit(

        X_train_vec,

        y_train_encoded
    )

    # ========================================================
    # STORE LABEL ENCODER
    # ========================================================

    model.label_encoder_ = (
        label_encoder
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