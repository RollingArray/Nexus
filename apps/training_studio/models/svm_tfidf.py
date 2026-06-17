"""
Linear SVM + TF-IDF Training Pipeline

Author:
-------
Ranjoy Sen

Purpose:
--------
Train and evaluate Support
Vector Machine models using TF-IDF
vectorized text features.

Why SVM:
--------------
- Excellent for sparse TF-IDF features
- Strong text classification performance
- Fast training and inference
- Enterprise-proven algorithm
"""

from sklearn.svm import (
    SVC
)

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from apps.training_studio.models.lr_tfidf import (
    fit_and_evaluate
)


# ============================================================
# TRAIN SVM + TFIDF
# ============================================================

def train_svm_tfidf(

    X_train,

    X_test,

    y_train,

    params
):

    vectorizer = TfidfVectorizer(

        max_features=
            params.get(
                "max_features",
                5000
            ),

        ngram_range=
            tuple(
                params.get(
                    "ngram_range",
                    (1, 2)
                )
            )
    )

    X_train_vec = (
        vectorizer.fit_transform(
            X_train
        )
    )

    X_test_vec = (
        vectorizer.transform(
            X_test
        )
    )

    model = SVC(

        kernel="linear",

        probability=True,

        C=params.get(
            "C",
            1.0
        ),

        max_iter=params.get(
            "max_iter",
            1000
        ),

        random_state=42
    )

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