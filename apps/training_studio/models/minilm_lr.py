"""
MiniLM + Logistic Regression

Author:
-------
Ranjoy Sen

Purpose:
--------
Train and evaluate Logistic Regression
models using MiniLM sentence embeddings.

Why MiniLM:
-----------
- Semantic understanding
- CPU friendly
- Small memory footprint
- Strong enterprise NLP performance

Why Logistic Regression:
------------------------
- Explainable
- Fast training
- Probability outputs
- Production proven
"""

from sklearn.linear_model import (
    LogisticRegression
)

from apps.training_studio.embeddings.minilm_embedder import (
    generate_embeddings
)

from apps.training_studio.models.lr_tfidf import (
    fit_and_evaluate
)

from apps.training_studio.models.model_factory import (
    build_logistic_regression
)

# ============================================================
# TRAIN MINILM + LR
# ============================================================

def train_minilm_lr(

    X_train,

    X_test,

    y_train,

    params=None
):

    params = params or {}

    # ========================================================
    # EMBEDDINGS
    # ========================================================

    X_train_vec = (

        generate_embeddings(
            X_train.tolist()
        )
    )

    X_test_vec = (

        generate_embeddings(
            X_test.tolist()
        )
    )

    # ========================================================
    # MODEL
    # ========================================================

    model = build_logistic_regression(
        params
    )

    # ========================================================
    # TRAIN
    # ========================================================

    model.fit(

        X_train_vec,

        y_train
    )

    # ========================================================
    # RETURN
    # ========================================================

    return (

        model,

        None,
        X_train_vec,
        X_test_vec
    )