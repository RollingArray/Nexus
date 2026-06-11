"""
Dataset Studio

Author:
-------
Ranjoy Sen

Purpose:
--------
Central workspace for dataset onboarding,
management, lifecycle operations, and preview.

Features:
---------
- Dataset upload
- Dataset registry
- Dataset preview
- Dataset lifecycle management
"""

import streamlit as st

from apps.dataset_studio.ui.components.dataset_upload import (
    render_dataset_upload
)

from apps.dataset_studio.ui.components.dataset_registry import (
    render_dataset_registry
)

from apps.dataset_studio.ui.components.dataset_preview import (
    render_dataset_preview
)

from apps.dataset_studio.ui.components.dataset_delete_confirmation import (
    render_dataset_delete_confirmation
)

from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.config.constants import (
    ICONS
)


# ============================================================
# MAIN SCREEN
# ============================================================

def render_dataset_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Dataset Studio",

        description="""
        Upload, manage, govern, and prepare enterprise
        datasets for AI model training and validation.
        """,

        icon_name=ICONS["dataset_studio"]
    )

    # ========================================================
    # WORKSPACE
    # ========================================================

    left_panel, right_panel = st.columns(
        [1, 2]
    )

    # ========================================================
    # LEFT PANEL
    # ========================================================

    with left_panel:

        render_dataset_upload()

    # ========================================================
    # RIGHT PANEL
    # ========================================================

    with right_panel:

        render_dataset_registry()

        render_dataset_delete_confirmation()

        render_dataset_preview()

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()