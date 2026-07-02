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

from shared.services.user_context_service import (
    UserContextService
)

from apps.user_studio.ui.user_screen import (
    render_user_screen
)

from shared.ui.theme import (
    apply_platform_theme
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
# PAGE THEME
# ============================================================
apply_platform_theme()
     
# ============================================================
# MAIN
# ============================================================

def main():

    user_service = (
        UserContextService()
    )

    user = (
        user_service.resolve_current_user()
    )

    if user is None:

        render_user_screen()

        return

    selected_page = (
        render_navigation()
    )

    render_selected_page(
        selected_page
    )


if __name__ == "__main__":
    main()
