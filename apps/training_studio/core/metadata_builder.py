"""
Model Metadata Builder

Author:
-------
Ranjoy Sen

Purpose:
--------
Constructs standardized metadata for
trained models and persisted artifacts.

Responsibilities:
-----------------
- Training metadata
- Model configuration
- Vectorizer configuration
- Evaluation metrics
- Diagnostic artifacts
- Dataset lineage information
"""

from shared.config.constants import (
    LABELS
)

from shared.utils.serializer import (
    to_serializable
)


# ============================================================
# BUILD MODEL METADATA
# ============================================================

def build_model_metadata(

    model_id,

    model_key,

    pipeline,

    algorithm,

    timestamp,

    model,

    vectorizer,

    params,

    results,

    dataset_info
):

    return {

        "model_id": model_id,

        "parent_model_id":

            (
                dataset_info or {}
            ).get(
                "parent_model_id"
            ),

        "model_key": model_key,

        "pipeline": pipeline,

        "algorithm": algorithm,

        "tags": [],

        "is_active": False,

        "created_at": timestamp,

        # ====================================================
        # METRICS
        # ====================================================

        "metrics": {

            "accuracy":
                float(results["accuracy"]),

            "precision":
                float(results["precision"]),

            "recall":
                float(results["recall"])
        },

        # ====================================================
        # MODEL PARAMS
        # ====================================================

        "model_params":

            {

                "C":
                    params.get("C"),

                "max_iter":
                    params.get("max_iter"),

                "solver":
                    params.get("solver"),

                "penalty":
                    params.get(
                        "penalty",
                        "l2"
                    ),

                "class_weight":
                    params.get(
                        "class_weight"
                    )
            }

            if model_key in [
                "tfidf_lr",
                "minilm_lr"
            ]

            else

            {

                "n_estimators":
                    params.get(
                        "n_estimators"
                    ),

                "max_depth":
                    params.get(
                        "max_depth"
                    ),

                "min_samples_split":
                    params.get(
                        "min_samples_split"
                    ),

                "class_weight":
                    params.get(
                        "class_weight"
                    )
            }

            if model_key == "tfidf_rf"

            else

            {

                "n_estimators":
                    params.get(
                        "n_estimators"
                    ),

                "max_depth":
                    params.get(
                        "max_depth"
                    ),

                "learning_rate":
                    params.get(
                        "learning_rate"
                    ),

                "subsample":
                    params.get(
                        "subsample"
                    ),

                "scale_pos_weight":
                    params.get(
                        "scale_pos_weight"
                    )
            },

        # ====================================================
        # VECTORIZER PARAMS
        # ====================================================

        "vectorizer_params": {

            "max_features":
                params.get(
                    "max_features"
                ),

            "ngram_range":
                list(
                    params.get(
                        "ngram_range",
                        (1, 2)
                    )
                ),

            "min_df":
                params.get(
                    "min_df"
                ),

            "stop_words":
                (
                    "english"
                    if params.get(
                        "use_stopwords"
                    )
                    else None
                )
        },

        # ====================================================
        # TRAINING DATA
        # ====================================================

        "training_data":
            dataset_info or {},

        # ====================================================
        # EVALUATION
        # ====================================================

        "evaluation_info": {

            "test_size": 0.2,

            "random_state": 42,

            "stratified": True,

            "baseline_threshold": 0.5
        },

        # ====================================================
        # FEATURE SPACE
        # ====================================================

        "feature_type":

            {

                "type":
                    "embedding",

                "embedding_model":
                    params.get(
                        "embedding_model"
                    ),

                "embedding_dimension":
                    384
            }

            if model_key == "minilm_lr"

            else

            {

                "type":
                    "tfidf",

                "vocab_size":
                    int(
                        len(
                            vectorizer.get_feature_names_out()
                        )
                    )
            },

        # ====================================================
        # LABELS
        # ====================================================

        "labels": {

            "positive":
                LABELS["POS"],

            "negative":
                LABELS["NEG"]
        },

        # ====================================================
        # DIAGNOSTICS
        # ====================================================

        "diagnostics":

            to_serializable({

                "confusion_matrix":
                    results[
                        "confusion_matrix"
                    ],

                "roc": {

                    "fpr":
                        results["plots"]["roc"][0],

                    "tpr":
                        results["plots"]["roc"][1],

                    "auc":
                        results["plots"]["roc"][2]
                },

                "pr": {

                    "precision":
                        results["plots"]["pr"][0],

                    "recall":
                        results["plots"]["pr"][1]
                },

                "features":
                    results["plots"]["features"],

                "confidence_bands":
                    results["plots"][
                        "confidence_bands"
                    ]
            }),

        # ====================================================
        # ARTIFACTS
        # ====================================================

        "artifacts":

            {

                "model":
                    "model.pkl",

                "label_encoder":
                    "label_encoder.pkl"
            }

            if model_key == "minilm_lr"

            else

            {

                "model":
                    "model.pkl",

                "vectorizer":
                    "vectorizer.pkl",

                "label_encoder":
                    "label_encoder.pkl"
            },
    }