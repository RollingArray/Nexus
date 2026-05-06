# ============================================================
# STEP 1: BOOTSTRAP ROOT (MINIMAL)
# ============================================================
import sys
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, "../../"))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from shared.config.bootstrap import bootstrap

bootstrap()
# ============================================================
# STEP 2: USE SHARED PATH SETUP (OPTIONAL BUT CLEAN)
# ============================================================
from shared.config.path_setup import setup_project_path
setup_project_path()

# ============================================================
# STEP 3: BOOTSTRAP STORAGE
# ============================================================
from shared.config.bootstrap import bootstrap
bootstrap()

# ============================================================
# NORMAL IMPORTS
# ============================================================
import streamlit as st

from apps.training_studio.ui.dataset_screen import render_dataset_screen
from apps.training_studio.ui.training_screen import render_training_screen
from apps.training_studio.ui.model_registry_screen import render_model_registry_screen
from apps.training_studio.ui.validation_screen import render_validation_screen

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(page_title="Training Studio", layout="wide")


# ============================================================
# NAVIGATION
# ============================================================
def render_navigation():
    st.sidebar.title("🧠 Training Studio")

    return st.sidebar.radio(
        "Navigate",
        ["Dataset Studio", "Training Engine", "Model Registry", "Model Validation"]
    )


# ============================================================
# MAIN
# ============================================================
def main():

    page = render_navigation()

    if page == "Dataset Studio":
        render_dataset_screen()

    elif page == "Training Engine":
        render_training_screen()
    
    elif page == "Model Registry":
        render_model_registry_screen()
    
    elif page == "Model Validation":
        render_validation_screen()
    


if __name__ == "__main__":
    main()
