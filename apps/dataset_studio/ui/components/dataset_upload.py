"""
Dataset Upload Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides dataset upload, validation,
preview and registration workflow.

Features:
---------
- Dataset type selection
- Excel upload
- Schema validation
- Dataset preview
- Dataset registration
"""

import streamlit as st
import pandas as pd

from shared.preprocessing.validator import (
    validate_dataset
)

from apps.dataset_studio.core.dataset_manager import (
    register_dataset
)

from shared.ui.components.guideline import (
    render_guideline
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.sub_section_title import (
    render_subsection_title
)

from shared.config.constants import (
    MATERIAL_ICONS
)


# ============================================================
# DATASET UPLOAD
# ============================================================

def render_dataset_upload():

    with st.container(border=True):

        # ====================================================
        # HEADER
        # ====================================================

        render_section_title(

            "Dataset Upload",

            "Upload governed training datasets for model development and validation."
        )

        # ====================================================
        # GUIDANCE
        # ====================================================

        render_guideline(

            title="Expected Dataset Structure",

            items=[
                "Excel files (.xlsx) with tabular data.",
                "Required columns: Technical Field Name	Business Friendly Term Name	Definition.",
                "Conform to enterprise dataset schema for successful registration."
            ]
        )

        # ====================================================
        # DATASET TYPE
        # ====================================================

        render_subsection_title(

            "Dataset Classification",

            "Specify the business category represented by the uploaded dataset."
        )

        dataset_type = st.radio(

            "Dataset Type",

            options=[
                "Tech Data",
                "No Tech Data"
            ],

            horizontal=True
        )

        # ====================================================
        # FILE UPLOAD
        # ====================================================

        render_subsection_title(

            "Upload Dataset",

            "Select an Excel dataset for validation and registration."
        )

        uploaded_file = st.file_uploader(

            "Please upload an Excel (.xlsx) file. All other file types will be rejected.",

            type=["xlsx"],

            key="dataset_upload"
        )

        if not uploaded_file:

            return None

        # ====================================================
        # LOAD DATA
        # ====================================================

        try:

            df = pd.read_excel(
                uploaded_file
            )

        except Exception as e:

            st.error(
                f"Unable to read dataset: {e}",
                icon=MATERIAL_ICONS["error"]
            )

            return None

        # ====================================================
        # VALIDATION
        # ====================================================

        missing_columns = validate_dataset(
            df
        )

        if missing_columns:

            st.error(
                f"Missing columns: {missing_columns}",
                icon=MATERIAL_ICONS["error"]
            )

            return None

        st.success(
            "Dataset schema validation passed.",
            icon=MATERIAL_ICONS["success"]
        )

        # ====================================================
        # PREVIEW
        # ====================================================

        render_subsection_title(

            "Dataset Preview",

            "Preview uploaded records before registration."
        )

        st.dataframe(

            df.head(25),

            use_container_width=True
        )

        # ====================================================
        # DATASET STATS
        # ====================================================

        c1, c2 = st.columns(2)

        c1.metric(
            "Rows",
            len(df)
        )

        c2.metric(
            "Columns",
            len(df.columns)
        )

        # ====================================================
        # SAVE
        # ====================================================

        if st.button(

            "Register Dataset",

            type="primary",

            use_container_width=True,

            icon=MATERIAL_ICONS["registry"]
        ):

            record = register_dataset(

                file=uploaded_file,

                df=df,

                dataset_type=dataset_type
            )

            st.success(
                f"Registered {record['display_name']}",
                icon=MATERIAL_ICONS["success"]
            )

            st.rerun()

        return {

            "dataset_type":
                dataset_type,

            "dataframe":
                df
        }