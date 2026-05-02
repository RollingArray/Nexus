# ============================================================
# STEP 1: SETUP PROJECT PATH
# ============================================================
from shared.config.path_setup import setup_project_path
setup_project_path()

# ============================================================
# STEP 2: BOOTSTRAP STORAGE
# ============================================================
from shared.config.bootstrap import bootstrap
bootstrap()

# ============================================================
# NORMAL IMPORTS
# ============================================================
import streamlit as st

from apps.training_studio.ui.dataset_screen import render_dataset_screen
from apps.training_studio.ui.training_screen import render_training_screen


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
        ["Dataset Studio", "Training Engine"]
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


if __name__ == "__main__":
    main()