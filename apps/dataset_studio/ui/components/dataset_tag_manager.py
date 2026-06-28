"""
Dataset Tag Manager

Author:
-------
Ranjoy Sen

Purpose:
--------
Manage dataset tag assignments and maintain
dataset categorization across the platform.

Features:
---------
- Assign tags to datasets
- Remove tags from datasets
- Create new tags
- Reuse platform-wide tags
- Persist dataset tag metadata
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

from apps.dataset_studio.core.dataset_tag_service import (
    update_dataset_tags
)

from shared.services.dialog_service import (
    get_dialog_payload,
    close_dialog
)

from shared.config.constants import (
    MATERIAL_ICONS
)

@st.dialog(
    "Dataset Tags",
    width="large"
)
def render_dataset_tag_manager():
    # ====================================================
    # TAG MANAGEMENT
    # ====================================================

    payload = (
        get_dialog_payload()
    )

    if not payload:

        return

    selected_dataset_id = (
        payload["dataset_id"]
    )

    datasets = (
        payload["datasets"]
    )

    if selected_dataset_id:

        render_section_title(

            None,

            """
            Organize datasets using reusable tags to improve
            discovery, categorization, and governance across
            training, validation, and prediction workflows.
            """
        )

        render_guideline(

            title="Managing Dataset Tags",

            items=[

                "Select existing tags to classify the dataset",

                "Add new tags to expand the platform tag catalog",

                "Deselect tags and save to remove them from the dataset",

                "Multiple tags can be assigned to a single dataset",

                "Tags remain available for reuse across other assets"
            ]
        )
    
    

    selected_dataset = next(

        (
            dataset
            for dataset in datasets

            if dataset["dataset_id"]
            == selected_dataset_id
        ),

        None
    )

    if not selected_dataset:

        return

    # ========================================================
    # SELECTED DATASET
    # ========================================================
    st.info(

        f"""
        Selected Dataset:
        {selected_dataset["display_name"]}
        """,
        icon=MATERIAL_ICONS["info"]
    )

    # ========================================================
    # AVAILABLE TAGS
    # ========================================================
    existing_tags = (
        selected_dataset.get(
            "tags",
            []
        )
    )

    available_tags = (
        load_tags()
    )

    selected_tags = st.pills(

        "Dataset Tags",

        options=available_tags,

        default=existing_tags,

        selection_mode="multi"
    )

    new_tags = st.text_input(

        "Add New Tag",

        placeholder=
            "Enter a new tag"
    )

    c1, c2 = st.columns(2)

    # ========================================================
    # SAVE
    # ========================================================
    with c1:
        if st.button(

            "Yes, Save Tags",

            type="primary",

            use_container_width=True,

            key="save_dataset_tags",

            icon=MATERIAL_ICONS["save"]
            
        ):

            # ------------------------------------
            # Add newly created tag to catalog
            # ------------------------------------

            if new_tags:

                add_tag(
                    new_tags
                )

                if (

                    new_tags
                    not in selected_tags

                ):

                    selected_tags.append(
                        new_tags
                    )

            # ------------------------------------
            # Save only dataset assignment
            # ------------------------------------

            update_dataset_tags(

                selected_dataset_id,

                selected_tags
            )

            st.success(
                "Dataset tags updated",
                icon=MATERIAL_ICONS["success"]
            )

            close_dialog()

            st.rerun()
        
    # ========================================================
    # SAVE
    # ========================================================
    
    with c2:
        if st.button(

            "Cancel",

            type="secondary",

            use_container_width=True,

            icon=MATERIAL_ICONS["close"]
        ):

            close_dialog()

            st.rerun()