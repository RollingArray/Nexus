import streamlit as st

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

# Future
# from apps.model_prediction_studio.ui.prediction_screen import (
#     render_prediction_screen
# )


# ============================================================
# PAGE REGISTRY
# ============================================================

PAGES = {

    "Dataset Studio":
        render_dataset_screen,

    "Training Studio":
        render_training_screen,

    "Model Registry Studio":
        render_model_registry_screen,

    "Model Validation Studio":
        render_validation_screen,

    # Future
    # "Model Prediction Studio":
    #     render_prediction_screen
}


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

def render_navigation():

    st.sidebar.title(
        "🧠 DataLense Platform"
    )

    st.sidebar.caption(
        "Enterprise AI Operations Platform"
    )

    selected_page = st.sidebar.radio(
        "Navigate",
        list(PAGES.keys())
    )

    return selected_page


# ============================================================
# PAGE ROUTER
# ============================================================

def render_selected_page(page_name):

    render_page = PAGES.get(page_name)

    if render_page:
        render_page()

    else:
        st.error(
            f"Unknown page: {page_name}"
        )
