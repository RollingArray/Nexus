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

def remove_none_values(data):

    if data is None:
        return None

    return {

        k: v

        for k, v in data.items()

        if v is not None
    }

# ============================================================
# BUILD MODEL METADATA
# ============================================================

def build_model_metadata(

    model_id,

    model_key,

    pipeline,

    algorithm,

    version,

    timestamp,

    model,

    vectorizer,

    params,

    results,

    dataset_info
):

    # ============================================================
    # MODEL PARAMS
    # ============================================================

    if model_key == "tfidf_lr": 

        model_params = {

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

    elif model_key == "tfidf_svm":

        model_params = {

            "C":
                params.get("C"),

            "max_iter":
                params.get(
                    "max_iter"
                )
        }
    
    elif model_key == "tfidf_rf":

        model_params = {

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

    elif model_key == "tfidf_xgb":

        model_params = {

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

        }

    elif model_key == "minilm_lr":

        model_params = {

            "C":
                params.get("C"),

            "max_iter":
                params.get(
                    "max_iter"
                )
        }

    else:

        model_params = {}
    
    # ============================================================
    # FEATURE GENERATION PARAMS
    # ============================================================

    vectorizer_params = None

    if model_key != "minilm_lr":

        vectorizer_params = {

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
        }
    
    # ====================================================
    # METRICS PARAMS
    # ====================================================

    metrics_param = {

        "accuracy":
            float(results["accuracy"]),

        "precision":
            float(results["precision"]),

        "recall":
            float(results["recall"])
    }

    # ====================================================
    # EVALUATION PARAMS
    # ====================================================

    evaluation_info_params =  {

        "test_size": 0.2,

        "random_state": 42,

        "stratified": True,

        "baseline_threshold": 0.5
    }

    # ====================================================
    # FEATURE SPACE PARAMS
    # ====================================================

    if model_key == "minilm_lr":
        feature_type_params = {

            "type":
                "embedding",

            "embedding_model":
                params.get(
                    "embedding_model"
                ),

            "embedding_dimension":
                384
        }
    else:
        feature_type_params = {

            "type":
                "tfidf",

            "vocab_size":
                int(
                    len(
                        vectorizer.get_feature_names_out()
                    )
                )
        }
    
    # ====================================================
    # LABELS PARAMS
    # ====================================================

    labels_params = {

        "positive":
            LABELS["POS"],

        "negative":
            LABELS["NEG"]
    }

    # ====================================================
    # DIAGNOSTICS PARAMS
    # ====================================================

    diagnostics_params = to_serializable(
        {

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
        }
    )

    # ====================================================
    # ARTIFACTS
    # ====================================================

    if model_key == "minilm_lr":
        artifacts_params = {

            "model":
                "model.pkl",

            "label_encoder":
                "label_encoder.pkl"
        }
    else:

        artifacts_params = {

            "model":
                "model.pkl",

            "vectorizer":
                "vectorizer.pkl",

            "label_encoder":
                "label_encoder.pkl"
        }

    # ====================================================
    # RETURN
    # ====================================================

    return {

        "model_id": 
            model_id,

        "parent_model_id":

            (
                dataset_info or {}
            ).get(
                "parent_model_id"
            ),

        "model_key": 
            model_key,

        "pipeline": 
            pipeline,

        "algorithm": 
            algorithm,

        "tags": [],

        "version": 
            version,

        "created_at": 
            timestamp,

        "metrics": 
            metrics_param,

        "model_params":

            remove_none_values(model_params),

        "vectorizer_params":

            remove_none_values(vectorizer_params),

        "training_data":
            dataset_info or {},

        "evaluation_info": 
            remove_none_values(evaluation_info_params),

        "feature_type":
            remove_none_values(feature_type_params),

        "labels": 
            remove_none_values(labels_params),

        "diagnostics":

            remove_none_values(diagnostics_params),

        "artifacts":
            remove_none_values(artifacts_params)
    }