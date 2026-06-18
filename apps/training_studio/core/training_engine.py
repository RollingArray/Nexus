from sklearn.model_selection import (
    train_test_split
)

from shared.config.constants import (
    TEXT_COLUMNS,
    TARGET_COLUMN,
    TEXT_FIELD_NAME,
    LABELS
)

from apps.training_studio.models.lr_tfidf import (
    train_lr_tfidf,
    fit_and_evaluate
)

from apps.training_studio.core.model_artifact_service import (
    save_trained_model
)

from apps.training_studio.config.model_catalog import (
    MODEL_CATALOG
)

from apps.training_studio.models.rf_tfidf import (
    train_rf_tfidf,
    fit_and_evaluate as fit_and_evaluate_rf
)

from apps.training_studio.models.xgb_tfidf import (
    train_xgb_tfidf,
    fit_and_evaluate as fit_and_evaluate_xgb
)

from apps.training_studio.models.lr_tfidf import (
    train_lr_tfidf,
    fit_and_evaluate
)

from apps.training_studio.models.rf_tfidf import (
    train_rf_tfidf,
    fit_and_evaluate as fit_and_evaluate_rf
)

from apps.training_studio.models.svm_tfidf import (
    train_svm_tfidf
)

from sklearn.preprocessing import (
    LabelEncoder
)

from sklearn.svm import (
    LinearSVC
)

from apps.training_studio.models.minilm_lr import (
    train_minilm_lr
)

# ============================================================
# TRAIN MODEL
# ============================================================

def train_model(

    df,

    model_key,

    params=None,

    dataset_info=None,

    status=None
):

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Preparing Dataset ..."
        )
    
    params = params or {}

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Preparing Training Data ..."
        )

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
    # XGBOOST CLASS BALANCING
    # ========================================================

    if model_key == "tfidf_xgb":

        class_counts = (
            y.value_counts()
        )

        majority_count = (
            class_counts.max()
        )

        minority_count = (
            class_counts.min()
        )

        params["scale_pos_weight"] = (

            majority_count
            /
            minority_count
        )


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

    catalog_entry = (
        MODEL_CATALOG[
            model_key
        ]
    )
        
    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Generating Features ..."
        )
    # ========================================================
    # MODEL ROUTING
    # ========================================================

    if model_key == "tfidf_lr":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_lr_tfidf(

                X_train,

                X_test,

                y_train,

                params
            )
        )

    elif model_key == "tfidf_rf":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_rf_tfidf(

                X_train,

                X_test,

                y_train,
                
                params
            )
        )

    elif model_key == "tfidf_xgb":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_xgb_tfidf(

                X_train,

                X_test,

                y_train,

                params
            )
        )
    
    elif model_key == "tfidf_svm":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_svm_tfidf(

                X_train,

                X_test,

                y_train,

                params
            )
        )
    
    elif model_key == "minilm_lr":

        model, vectorizer, X_train_vec, X_test_vec = (

            train_minilm_lr(

                X_train,

                X_test,

                y_train,

                params
            )
        )

    else:

        raise NotImplementedError(
            f"{model_key} not implemented"
        )

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Running Validation ..."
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

    results["feature_type"] = (
        catalog_entry["feature_type"]
    )
        
    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Building Diagnostics ..."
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

                model_key=model_key,

                params=params,

                results=results,

                dataset_info=dataset_info
            )
    }