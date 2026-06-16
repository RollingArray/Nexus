
import streamlit as st
import pandas as pd

# ✅ Reusable components
from apps.model_registry_studio.core.registry_service import load_registry, load_metadata
from apps.model_registry_studio.ui.components.model_selector import render_model_selector
from apps.model_registry_studio.ui.components.safety_banner import render_safety_banner
from apps.model_registry_studio.ui.components.model_panel import render_model_panel
from apps.model_registry_studio.ui.components.registry_table import render_registry_table
from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.config.constants import (
    ICONS
)

from apps.model_registry_studio.ui.components.model_tag_manager import (
    render_model_tag_manager
)


# ===========================
# Main Screen Renderer
# ===========================
def render_model_registry_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Model Registry Studio",

        description="""
        Manage model versions, deployment status, and lifecycle governance
        to ensure trusted and controlled AI model operations.
        """,

        icon_name=ICONS["model_registry_studio"]
    )

    # -------------------------
    # Load registry and display table
    # -------------------------
    registry = load_registry()

    # ========================================================
    # ENRICH REGISTRY WITH TAGS
    # ========================================================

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

    # -------------------------
    # Validation
    # -------------------------
    if not registry:
        st.info("No models available")
        return

    # Convert to DataFrame for easier handling in components
    df = pd.DataFrame(registry).sort_values("accuracy", ascending=False)

    # -------------------------
    # MODEL REGISTRY & TAG MANAGEMENT
    # -------------------------
    render_registry_table(df, registry)
        

    # -------------------------
    # Model Comparison Selector
    # -------------------------

    model_a, model_b, get_model_path = render_model_selector(df)

    meta_a = load_metadata(get_model_path(model_a))
    meta_b = None if model_b == "-- Select Model --" else load_metadata(get_model_path(model_b))
    
    # -------------------------
    # Load Model A (always)
    # -------------------------
    meta_a = load_metadata(get_model_path(model_a))

    # -------------------------
    # Load Model B (only if selected)
    # -------------------------
    meta_b = None

    if model_b != "-- Select Model --":
        meta_b = load_metadata(get_model_path(model_b))

    # -------------------------
    # Validation
    # -------------------------
    if not meta_a:
        st.error("Failed to load Model A")
        return

    if model_a != model_b:
        # Model B is optional, but if selected it must load successfully
        render_safety_banner(model_a, model_b, meta_a, meta_b)

    # -------------------------
    # Render side-by-side panels
    # -------------------------

    col1, col2 = st.columns(2)

    with col1:
        # Model A always shows
        render_model_panel(f"🅰️ {model_a}", meta_a)

    with col2:
        # Model B only shows if a different model is selected
        if model_a == model_b or model_b == "-- Select Model --":
            st.info("Select a different model in the dropdown to compare side-by-side")
        else:
            # Model B panel only shows if a different model is selected
            render_model_panel(f"🅱️ {model_b}", meta_b)
    
    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()
