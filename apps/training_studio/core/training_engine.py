from sklearn.model_selection import (
    train_test_split
)

from shared.config.constants import (
    TEXT_COLUMNS,
    TARGET_COLUMN,
    TEXT_FIELD_NAME
)

from apps.training_studio.models.lr_tfidf import (
    train_lr_tfidf,
    fit_and_evaluate
)

from apps.training_studio.core.model_artifact_service import (
    save_trained_model
)


# ============================================================
# TRAIN MODEL
# ============================================================

def train_model(

    df,

    algorithm="Logistic Regression",

    params=None,

    dataset_info=None
):

    params = params or {}

    # ========================================================
    # TEXT PREPARATION
    # ========================================================

    df[TEXT_FIELD_NAME] = (

        df[TEXT_COLUMNS]

        .fillna("")

        .astype(str)

        .agg(
            " ".join,
            axis=1
        )
    )

    X = df[
        TEXT_FIELD_NAME
    ]

    y = df[
        TARGET_COLUMN
    ]

    # ========================================================
    # SPLIT
    # ========================================================

    X_train, X_test, y_train, y_test = (

        train_test_split(

            X,

            y,

            test_size=0.2,

            random_state=42,

            stratify=y
        )
    )

    # ========================================================
    # MODEL ROUTING
    # ========================================================

    if algorithm == "Logistic Regression":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_lr_tfidf(

                X_train,

                X_test,

                y_train,

                params
            )
        )

    else:

        raise NotImplementedError(
            f"{algorithm} not implemented"
        )

    # ========================================================
    # EVALUATION
    # ========================================================

    results = fit_and_evaluate(

        model,

        vectorizer,

        X_train_vec,

        X_test_vec,

        y_train,

        y_test,

        params
    )

    # ========================================================
    # SAVE CALLBACK
    # ========================================================

    return {

        **results,

        "save_model": lambda:
            save_trained_model(

                model=model,

                vectorizer=vectorizer,

                algorithm=algorithm,

                params=params,

                results=results,

                dataset_info=dataset_info
            )
    }