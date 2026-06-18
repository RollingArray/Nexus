"""
Model Catalog

Author:
-------
Ranjoy Sen

Purpose:
--------
Central registry of supported
training pipelines.

Used By:
--------
- Training Studio
- Model Registry
- Artifact Service
- Training Engine
"""

# ============================================================
# MODEL CATALOG
# ============================================================

from apps.training_studio.ui.components.training_parameters.lr_parameters import (
    render_lr_parameters
)

from apps.training_studio.ui.components.training_parameters.rf_parameters import (
    render_rf_parameters
)

from apps.training_studio.ui.components.training_parameters.xgb_parameters import (
    render_xgb_parameters
)

from apps.training_studio.ui.components.training_parameters.svm_parameters import (
    render_svm_parameters
)

from apps.training_studio.ui.components.training_parameters.minilm_lr_parameters import (
    render_minilm_lr_parameters
)

MODEL_CATALOG = {

    "tfidf_lr": {

        "display_name":
            "TF-IDF + Logistic Regression",

        "short_name":
            "lr",

        "algorithm":
            "Logistic Regression",

        "feature_type":
            "tfidf"
    },

    "tfidf_rf": {

        "display_name":
            "TF-IDF + Random Forest",

        "short_name":
            "rf",

        "algorithm":
            "Random Forest",
        
        "feature_type":
            "tfidf"
    },

    "tfidf_xgb": {

        "display_name":
            "TF-IDF + XGBoost",

        "short_name":
            "xgb",

        "algorithm":
            "XGBoost",
        
        "feature_type":
            "tfidf"
    },

    "tfidf_svm": {

        "display_name":
            "TF-IDF + Support Vector Machine",

        "short_name":
            "svm",

        "algorithm":
            "Linear Support Vector Machine",
        
        "feature_type":
            "tfidf"
    },
    "minilm_lr": {

        "display_name":
            "MiniLM + Logistic Regression",

        "short_name":
            "minilm_lr",

        "algorithm":
            "MiniLM Embeddings + Logistic Regression",

        "feature_type":
            "embedding"
    }
}

PARAMETER_RENDERERS = {

    "tfidf_lr":
        render_lr_parameters,

    "tfidf_rf":
        render_rf_parameters,
    
    "tfidf_xgb":
        render_xgb_parameters,
    
    "tfidf_svm":
        render_svm_parameters,

    "minilm_lr":
        render_minilm_lr_parameters,
}