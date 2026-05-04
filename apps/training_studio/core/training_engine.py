"""
Training Engine

Handles:
--------
- Data preparation
- Model training
- Metric computation
- Model persistence

Design:
-------
- Accepts pre-combined dataset (Tech + Non-Tech)
- Uses 'Tag' as label column
- Algorithm-agnostic (extensible)
"""

from sklearn.model_selection import train_test_split
from datetime import datetime
import os
import joblib

from apps.training_studio.ui.components import confusion_matrix
from shared.config.constants import MODEL_STORAGE_PATH
from apps.training_studio.models.lr_tfidf import train_lr_tfidf, fit_and_evaluate
import json
from sklearn.preprocessing import LabelEncoder
from shared.config.storage import load_json, save_json
from shared.config.constants import MODEL_STORAGE_PATH, MODEL_REGISTRY_PATH, TEXT_COLUMNS, TARGET_COLUMN, TEXT_FIELD_NAME, LABELS
from shared.utils.serializer import dump_json_safe, to_serializable

def train_model(df, algorithm="Logistic Regression", params=None, dataset_info=None):

    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder

    params = params or {}

    # ================= TEXT =================
    df[TEXT_FIELD_NAME] = (
        df[TEXT_COLUMNS]
        .fillna("")
        .astype(str)
        .agg(" ".join, axis=1)
    )

    X = df[TEXT_FIELD_NAME]
    y = df[TARGET_COLUMN]

    # ================= SPLIT (FIRST!) =================
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # ================= MODEL ROUTING =================
    if algorithm == "Logistic Regression":

        model, vectorizer, X_train_vec, X_test_vec = train_lr_tfidf(
            X_train,
            X_test,
            y_train,
            params
        )

    else:
        raise NotImplementedError(f"{algorithm} not implemented")

    # ================= EVALUATION =================
    results = fit_and_evaluate(
        model,
        vectorizer,
        X_train_vec,
        X_test_vec,
        y_train,
        y_test,
        params
    )

    # ================= SAVE =================
    def save_model():

        os.makedirs(MODEL_STORAGE_PATH, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        algo_map = {
            "Logistic Regression": "lr"
        }

        algo_short = algo_map.get(algorithm, "model")

        model_id = f"model_{algo_short}_{timestamp}"
        model_dir = os.path.join(MODEL_STORAGE_PATH, model_id)

        os.makedirs(model_dir, exist_ok=True)

        # -------- FILE PATHS --------
        model_path = os.path.join(model_dir, "model.pkl")
        vectorizer_path = os.path.join(model_dir, "vectorizer.pkl")
        encoder_path = os.path.join(model_dir, "label_encoder.pkl")
        metadata_path = os.path.join(model_dir, "metadata.json")

        # -------- SAVE ARTIFACTS --------
        joblib.dump(model, model_path)
        joblib.dump(vectorizer, vectorizer_path)

        # Label encoder (consistent)
        le = LabelEncoder()
        le.fit(["Tech Data", "No Tech Data"])
        joblib.dump(le, encoder_path)

        # -------- METADATA --------
        metadata = {
            "model_id": model_id,
            "algorithm": algorithm,
            "created_at": timestamp,

            # -----------------------
            # METRICS
            # -----------------------
            "metrics": {
                "accuracy": float(results["accuracy"]),
                "precision": float(results["precision"]),
                "recall": float(results["recall"])
            },

            # -----------------------
            # MODEL PARAMS
            # -----------------------
            "model_params": {
                "C": params.get("C"),
                "max_iter": params.get("max_iter"),
                "solver": params.get("solver"),
                "penalty": params.get("penalty", "l2"),
                "class_weight": params.get("class_weight")
            },

            # -----------------------
            # VECTORIZER PARAMS
            # -----------------------
            "vectorizer_params": {
                "max_features": params.get("max_features"),
                "ngram_range": list(params.get("ngram_range", (1, 2))),
                "min_df": params.get("min_df"),
                "stop_words": "english" if params.get("use_stopwords") else None
            },

            # -----------------------
            # DATA INFO
            # -----------------------
            "training_data": dataset_info if dataset_info else {},

            "evaluation_info": {
                "test_size": 0.2,
                "random_state": 42,
                "stratified": True,
                "baseline_threshold": 0.5
            },

            # -----------------------
            # FEATURE SPACE
            # -----------------------
            "feature_space": {
                "vocab_size": int(len(vectorizer.get_feature_names_out()))
            },

            # -----------------------
            # LABELS (SAFE SOURCE)
            # -----------------------
            "labels": {
                "positive": LABELS["POS"],
                "negative": LABELS["NEG"]
            },

            # -----------------------
            # DIAGNOSTICS
            # -----------------------
            "diagnostics": to_serializable({
                "confusion_matrix": results["confusion_matrix"],
                "roc": {
                    "fpr": results["plots"]["roc"][0],
                    "tpr": results["plots"]["roc"][1],
                    "auc": results["plots"]["roc"][2],
                },
                "pr": {
                    "precision": results["plots"]["pr"][0],
                    "recall": results["plots"]["pr"][1],
                },
                "features": results["plots"]["features"],
                "confidence_bands": results["plots"]["confidence_bands"]
            }),

            # -----------------------
            # ARTIFACTS
            # -----------------------
            "artifacts": {
                "model": "model.pkl",
                "vectorizer": "vectorizer.pkl",
                "label_encoder": "label_encoder.pkl"
            }
        }

        dump_json_safe(metadata, metadata_path)

        # -------- UPDATE REGISTRY --------
        registry = load_json(MODEL_REGISTRY_PATH)

        registry.append({
            "model_id": model_id,
            "algorithm": algorithm,
            "accuracy": metadata["metrics"]["accuracy"],
            "precision": metadata["metrics"]["precision"],
            "recall": metadata["metrics"]["recall"],
            "created_at": timestamp,
            "path": model_dir
        })

        save_json(MODEL_REGISTRY_PATH, registry)

        return {
            "model_dir": model_dir,
            "metadata": metadata
        }

    return {
        **results,
        "save_model": save_model
    }