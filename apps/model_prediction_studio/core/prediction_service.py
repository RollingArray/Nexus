import os
import joblib
import pandas as pd

from apps.model_registry_studio.core.registry_service import (
    load_registry
)

from apps.model_prediction_studio.core.prediction_engine import (
    run_predictions
)

from shared.config.storage import (
    load_json
)


# ============================================================
# GET ACTIVE MODEL
# ============================================================

def get_active_model():

    registry = load_registry()

    for model in registry:

        if model.get("is_active"):

            return model

    return None


# ============================================================
# LOAD ACTIVE MODEL ARTIFACTS
# ============================================================

def load_active_model_artifacts():

    active_model = get_active_model()

    if not active_model:

        raise Exception(
            "No active model configured"
        )

    model_path = active_model["path"]

    # ========================================================
    # FILE PATHS
    # ========================================================

    model_file = os.path.join(
        model_path,
        "model.pkl"
    )

    vectorizer_file = os.path.join(
        model_path,
        "vectorizer.pkl"
    )

    metadata_file = os.path.join(
        model_path,
        "metadata.json"
    )

    metadata = load_json(
        metadata_file
    )

    feature_space = (

        metadata.get(
            "feature_space",
            {}
        )
    )

    feature_type = (

        feature_space.get(
            "type",
            "tfidf"
        )
    )

    # ========================================================
    # VALIDATE FILES
    # ========================================================

    required_files = [
        model_file,
        metadata_file
    ]

    for file in required_files:

        if not os.path.exists(file):

            raise FileNotFoundError(
                f"Missing artifact: {file}"
            )

    # ========================================================
    # LOAD ARTIFACTS
    # ========================================================

    model = joblib.load(
        model_file
    )

    # ========================================================
    # LOAD FEATURE ARTIFACT
    # ========================================================

    if feature_type == "tfidf":

        vectorizer = joblib.load(
            vectorizer_file
        )

    else:

        vectorizer = None

    # ========================================================
    # DEPLOYMENT CONFIG
    # ========================================================

    deployment_config = metadata.get(
        "deployment_config",
        {}
    )

    threshold = deployment_config.get(
        "threshold",
        0.85
    )

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "model": model,

        "vectorizer": vectorizer,

        "metadata": metadata,

        "feature_type": feature_type,

        "threshold": threshold,

        "model_id": active_model["model_id"],

        "model_path": model_path
    }


# ============================================================
# EXECUTE PREDICTION PIPELINE
# ============================================================

def execute_prediction_pipeline(
    df,
    text_columns
):

    # ========================================================
    # LOAD ARTIFACTS
    # ========================================================

    artifacts = (
        load_active_model_artifacts()
    )

    model = artifacts["model"]

    vectorizer = artifacts["vectorizer"]

    threshold = artifacts["threshold"]

    metadata = artifacts["metadata"]

    model_id = artifacts["model_id"]

    # ========================================================
    # RUN INFERENCE
    # ========================================================

    prediction_results = run_predictions(
        model=model,
        vectorizer=vectorizer,
        df=df,
        text_columns=text_columns,
        threshold=threshold,
        feature_type=artifacts.get(
            "feature_type",
            "tfidf"
        )
    )

    # ========================================================
    # RESULT DATAFRAME
    # ========================================================

    result_df = prediction_results["results"]

    # ========================================================
    # SUMMARY
    # ========================================================

    summary = {

        "total_records":
            len(result_df),

        "predicted_nontech":
            int(
                (
                    result_df["Action"]
                    == "Auto Process"
                ).sum()
            ),

        "predicted_tech":
            int(
                (
                    result_df["Action"]
                    == "Needs Review"
                ).sum()
            ),

        "avg_confidence":
            round(
                (
                    result_df["Confidence"].mean()
                ) * 100,
                2
            ),

        "threshold":
            threshold,

        "model_id":
            model_id,

        "runtime_seconds":
            0
    }

    # ========================================================
    # RETURN
    # ========================================================

    return {

        "results":
            result_df,

        "summary":
            summary,

        "metadata":
            metadata
    }