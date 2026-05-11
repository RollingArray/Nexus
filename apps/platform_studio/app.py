import sys
import os

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_ROOT = os.path.abspath(
    os.path.join(CURRENT_DIR, "../../")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from shared.config.bootstrap import bootstrap
from shared.config.path_setup import setup_project_path

setup_project_path()
bootstrap()

import streamlit as st

from apps.platform_studio.core.navigation import (
    render_navigation,
    render_selected_page
)

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="DataLense Platform",
    page_icon="🧠",
    layout="wide"
)

# ============================================================
# MAIN
# ============================================================

def main():

    selected_page = render_navigation()

    render_selected_page(
        selected_page
    )


if __name__ == "__main__":
    main()
