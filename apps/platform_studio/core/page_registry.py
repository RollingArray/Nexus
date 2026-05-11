from shared.config.constants import (
    ICONS
)

# ============================================================
# DATASET STUDIO
# ============================================================

from apps.dataset_studio.ui.dataset_screen import (
    render_dataset_screen
)

# ============================================================
# TRAINING STUDIO
# ============================================================

from apps.training_studio.ui.training_screen import (
    render_training_screen
)

# ============================================================
# MODEL REGISTRY STUDIO
# ============================================================

from apps.model_registry_studio.ui.model_registry_screen import (
    render_model_registry_screen
)

# ============================================================
# MODEL VALIDATION STUDIO
# ============================================================

from apps.model_validation_studio.ui.validation_screen import (
    render_validation_screen
)

# ============================================================
# MODEL PREDICTION STUDIO
# ============================================================

from apps.model_prediction_studio.ui.prediction_screen import (
    render_prediction_screen
)


# ============================================================
# PAGE REGISTRY
# ============================================================

PAGES = {

    "Dataset Studio": {

        "icon": ICONS[
            "dataset_studio"
        ],

        "renderer":
            render_dataset_screen
    },

    "Training Studio": {

        "icon": ICONS[
            "training_studio"
        ],

        "renderer":
            render_training_screen
    },

    "Model Registry Studio": {

        "icon": ICONS[
            "model_registry_studio"
        ],

        "renderer":
            render_model_registry_screen
    },

    "Model Validation Studio": {

        "icon": ICONS[
            "model_validation_studio"
        ],

        "renderer":
            render_validation_screen
    },

    "Model Prediction Studio": {

        "icon": ICONS[
            "model_prediction_studio"
        ],

        "renderer":
            render_prediction_screen
    }
}
