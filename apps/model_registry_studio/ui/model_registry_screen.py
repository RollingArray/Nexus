"""
Model Registry Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Central workspace for model governance,
comparison, deployment management,
and lifecycle operations.

Features:
---------
Responsibilities:
-----------------
- Load and display registered models
- Manage model deployment lifecycle
- Support model governance workflows
- Compare model performance and metadata
- Validate deployment readiness
- Provide model diagnostics and insights
"""

# ============================================================
# STANDARD LIBRARIES
# ============================================================

import streamlit as st
import pandas as pd


# ============================================================
# REGISTRY SERVICES
# ============================================================

from apps.model_registry_studio.core.registry_service import (
    load_registry,
    load_metadata
)


# ============================================================
# UI COMPONENTS
# ============================================================

from apps.model_registry_studio.ui.components.registry_table import (
    render_registry_table
)

from apps.model_registry_studio.ui.components.model_selector import (
    render_model_selector
)

from apps.model_registry_studio.ui.components.model_panel import (
    render_model_panel
)

from apps.model_registry_studio.ui.components.safety_banner import (
    render_safety_banner
)

from apps.model_registry_studio.ui.components.model_promote_confirmation import (
    render_model_promote_confirmation
)

# ============================================================
# SHARED COMPONENTS
# ============================================================

from shared.ui.components.dialog_router import (
    render_dialog_router
)

from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.config.constants import (
    ICONS,
    MATERIAL_ICONS
)


# ============================================================
# ENRICH REGISTRY
# ============================================================

def enrich_registry(
    registry
):

    for model in registry:

        metadata = load_metadata(
            model["path"]
        )

        model["tags"] = (

            metadata.get(
                "tags",
                []
            )

            if metadata

            else []
        )

    return registry


# ============================================================
# MAIN SCREEN
# ============================================================

def render_model_registry_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Model Registry Studio",

        description="""
        Manage model versions, deployment status,
        and lifecycle governance to ensure trusted
        and controlled AI model operations.
        """,

        icon_name=ICONS[
            "model_registry_studio"
        ]
    )

    # ========================================================
    # LOAD REGISTRY
    # ========================================================

    registry = enrich_registry(
        load_registry()
    )

    # ========================================================
    # VALIDATION
    # ========================================================

    if not registry:

        st.info(
            "No models available",
            icon=MATERIAL_ICONS["info"]
        )

        return

    # ========================================================
    # REGISTRY DATAFRAME
    # ========================================================

    df = pd.DataFrame(
        registry
    ).sort_values(

        "accuracy",

        ascending=False
    )

    # ========================================================
    # MODEL REGISTRY
    # ========================================================

    render_registry_table(

        df,

        registry
    )

    # ========================================================
    # PROMOTION CONFIRMATION
    # ========================================================

    render_dialog_router()

    

    # ========================================================
    # MODEL SELECTION
    # ========================================================

    model_a, model_b, get_model_path = (
        render_model_selector(
            df
        )
    )


    # ========================================================
    # LOAD MODEL METADATA
    # ========================================================

    meta_a = load_metadata(
        get_model_path(
            model_a
        )
    )

    meta_b = None

    if model_b != "-- Select Model --":

        meta_b = load_metadata(
            get_model_path(
                model_b
            )
        )

    # ========================================================
    # VALIDATION
    # ========================================================

    if not meta_a:

        st.error(
            "Failed to load Model A",
            icon=MATERIAL_ICONS["error"]
        )

        return

    # ========================================================
    # SAFETY COMPARISON
    # ========================================================

    if model_a != model_b:

        render_safety_banner(

            model_a,

            model_b,

            meta_a,

            meta_b
        )

    # ========================================================
    # MODEL COMPARISON PANELS
    # ========================================================

    col1, col2 = st.columns(2)

    with col1:

        render_model_panel(

            f"🅰️ {model_a}",

            meta_a
        )

    with col2:

        if (

            model_a == model_b

            or

            model_b == "-- Select Model --"
        ):

            st.info(
                """
                Select a different model
                to compare side-by-side.
                """,
                icon=MATERIAL_ICONS["info"]
            )

        else:

            render_model_panel(

                f"🅱️ {model_b}",

                meta_b
            )
    
    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()