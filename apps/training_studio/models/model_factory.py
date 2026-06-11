from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.linear_model import (
    LogisticRegression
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