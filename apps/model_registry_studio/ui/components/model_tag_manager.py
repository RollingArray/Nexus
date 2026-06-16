"""
Model Tag Manager

Author:
-------
Ranjoy Sen

Purpose:
--------
Manage model classification tags used for
organization, governance, and discoverability.

Responsibilities:
-----------------
- Assign tags to models
- Remove tags from models
- Create reusable platform tags
- Persist model tag assignments
- Reuse centralized tag catalog
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.guideline import (
    render_guideline
)

from shared.services.tag_service import (

    load_tags,

    add_tag
)

from apps.model_registry_studio.core.model_tag_service import (
    update_model_tags
)


# ============================================================
# MODEL TAG MANAGER
# ============================================================

@st.dialog(
    " ",
    width="large"
)
def render_model_tag_manager(
    registry
):

    selected_model_id = (
        st.session_state.get(
            "selected_model_for_tags"
        )
    )

    if not selected_model_id:

        return

    selected_model = next(

        (
            model
            for model in registry

            if model["model_id"]
            == selected_model_id
        ),

        None
    )

    if not selected_model:

        return

    # ========================================================
    # HEADER
    # ========================================================

    render_section_title(

        "⚙️ Model Tags",

        """
        Organize trained models using reusable tags
        to improve discoverability, governance,
        deployment management, and model lifecycle
        operations.
        """
    )

    render_guideline(

        title="Managing Model Tags",

        items=[

            "Select existing tags to classify the model",

            "Add new tags to expand the platform tag catalog",

            "Deselect tags and save to remove them from the model",

            "Multiple tags can be assigned to a single model",

            "Tags remain available for reuse across datasets and models"
        ]
    )

    # ========================================================
    # SELECTED MODEL
    # ========================================================

    st.info(

        f"""
        Selected Model:
        {selected_model['model_id']}
        """
    )
    
    # ========================================================
    # LOAD TAGS
    # ========================================================

    existing_tags = (
        selected_model.get(
            "tags",
            []
        )
    )

    available_tags = (
        load_tags()
    )

    # ========================================================
    # TAG SELECTION
    # ========================================================

    selected_tags = st.pills(

        "Model Tags",
        
        options=available_tags,

        default=existing_tags,

        selection_mode="multi"
    )

    # ========================================================
    # NEW TAG
    # ========================================================

    new_tag = st.text_input(

        "Add New Tag",

        placeholder=
            "Enter a new tag"
    )

    # ========================================================
    # SAVE
    # ========================================================

    if st.button(

        "Save Tags",

        key="save_model_tags"
    ):

        if new_tag:

            add_tag(
                new_tag
            )

            if (

                new_tag
                not in selected_tags

            ):

                selected_tags.append(
                    new_tag
                )

        update_model_tags(

            selected_model["path"],

            selected_tags
        )

        st.success(
            "Model tags updated"
        )

        st.rerun()