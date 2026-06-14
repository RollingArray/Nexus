"""
Model Factory

Author:
-------
Ranjoy Sen

Purpose:
--------
Creates vectorizers and machine
learning model instances used by
training pipelines.
"""

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from xgboost import (
    XGBClassifier
)

from sklearn.linear_model import (
    LogisticRegression
)

from sklearn.ensemble import (
    RandomForestClassifier
)

from sklearn.linear_model import (
    LogisticRegression
)

from sklearn.ensemble import (
    RandomForestClassifier
)


# ============================================================
# TFIDF VECTORIZER
# ============================================================

def build_tfidf_vectorizer(
    params
):

    max_features = params.get(
        "max_features",
        3000
    )

    ngram_range = params.get(
        "ngram_range",
        (1, 2)
    )

    min_df = params.get(
        "min_df",
        2
    )

    use_stopwords = params.get(
        "use_stopwords",
        True
    )

    stop_words = (
        "english"
        if use_stopwords
        else None
    )

    return TfidfVectorizer(

        max_features=max_features,

        ngram_range=ngram_range,

        min_df=min_df,

        stop_words=stop_words
    )


# ============================================================
# LOGISTIC REGRESSION
# ============================================================

def build_logistic_regression(
    params
):

    C = params.get(
        "C",
        1.0
    )

    max_iter = params.get(
        "max_iter",
        500
    )

    solver = params.get(
        "solver",
        "liblinear"
    )

    class_weight = params.get(
        "class_weight",
        "balanced"
    )

    if class_weight == "none":

        class_weight = None

    penalty = params.get(
        "penalty",
        "l2"
    )

    # ========================================================
    # SOLVER COMPATIBILITY
    # ========================================================

    if solver == "liblinear":

        allowed_penalties = [
            "l1",
            "l2"
        ]

    else:

        allowed_penalties = [
            "l2"
        ]

    if penalty not in allowed_penalties:

        penalty = "l2"

    return LogisticRegression(

        C=C,

        max_iter=max_iter,

        solver=solver,

        class_weight=class_weight,

        penalty=penalty,

        random_state=42
    )

# ============================================================
# RANDOM FOREST
# ============================================================

def build_random_forest(
    params
):

    n_estimators = params.get(
        "n_estimators",
        200
    )

    max_depth = params.get(
        "max_depth"
    )

    min_samples_split = params.get(
        "min_samples_split",
        2
    )

    class_weight = params.get(
        "class_weight",
        "balanced"
    )

    if class_weight == "none":

        class_weight = None

    return RandomForestClassifier(

        n_estimators=n_estimators,

        max_depth=max_depth,

        min_samples_split=min_samples_split,

        class_weight=class_weight,

        random_state=42,

        n_jobs=-1
    )

# ============================================================
# XGBOOST
# ============================================================

def build_xgboost(
    params
):

    n_estimators = params.get(
        "n_estimators",
        300
    )

    max_depth = params.get(
        "max_depth",
        6
    )

    learning_rate = params.get(
        "learning_rate",
        0.1
    )

    subsample = params.get(
        "subsample",
        0.8
    )
    scale_pos_weight = params.get(
        "scale_pos_weight",
        1.0
    )



    return XGBClassifier(

        n_estimators=n_estimators,

        max_depth=max_depth,

        learning_rate=learning_rate,

        subsample=subsample,

        scale_pos_weight=scale_pos_weight,

        objective="binary:logistic",

        eval_metric="logloss",

        random_state=42,

        n_jobs=-1
    )