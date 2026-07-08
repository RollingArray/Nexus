import streamlit as st
import pandas as pd

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)
from shared.ui.components.sub_section_title import (
    render_subsection_title
)


# ============================================================
# LOAD FILE
# ============================================================

def load_uploaded_file(file):

    if file.name.endswith(".xlsx"):

        return pd.read_excel(file)

    return pd.read_csv(file)


# ============================================================
# PREDICTION DATASET UPLOAD
# ============================================================

def render_prediction_upload():

    with st.container(border=True):

        render_section_title(
            "Prediction Dataset",
            "Upload one or more datasets for runtime AI classification."
        )

        # ====================================================
        # FILE UPLOAD
        # ====================================================

        st.info(
            """
            ###### Supported Files

            - CSV (`.csv`)
            - Excel (`.xlsx`)

            ###### Typical Dataset Content

            - Technical field names
            - Business-friendly labels
            - Column descriptions
            - Metadata definitions
            - Data dictionaries
            - Enterprise schema inventories

            ###### AI Processing

            The AI model analyzes selected text columns
            to classify records as:

            - ✅ No Tech Fields
            - ⚠️ Tech Fields (Needs Review)
            """,
            icon=MATERIAL_ICONS["info"]
        )


        uploaded_files = st.file_uploader(
            "Please upload an Excel (.xlsx) / CSV file. All other file types will be rejected.",
            type=["csv", "xlsx"],
            accept_multiple_files=True,
            key="prediction_upload"
        )

        if not uploaded_files:

            return None

        # ====================================================
        # LOAD DATASETS
        # ====================================================

        datasets = {}

        for file in uploaded_files:

            try:

                df = load_uploaded_file(file)

                datasets[file.name] = df

            except Exception as e:

                st.error(
                    f"Error reading {file.name}: {e}",
                    icon=MATERIAL_ICONS["error"]
                )

        if not datasets:

            return None

        # ====================================================
        # DATASET SELECTION
        # ====================================================

        selected_dataset_name = st.selectbox(
            "Select Dataset",
            options=list(datasets.keys()),
            key="selected_prediction_dataset"
        )

        df_prediction = datasets[
            selected_dataset_name
        ]

        # ====================================================
        # PREVIEW
        # ====================================================

        render_subsection_title(

            "Dataset Preview",

            "Preview uploaded records before registration."
        )

        st.dataframe(
            df_prediction.head(),
            use_container_width=True
        )

        # ====================================================
        # SUMMARY
        # ====================================================

        c1, c2 = st.columns(2)

        c1.metric(
            "Total Records",
            len(df_prediction)
        )

        c2.metric(
            "Total Columns",
            len(df_prediction.columns)
        )

        # ====================================================
        # TEXT CONFIGURATION
        # ====================================================

        render_subsection_title(

            title="Configure Dataset",

            description="""
            Select the text columns.
            """,
        )

        text_columns = st.multiselect(
            "Select Text Columns",
            options=df_prediction.columns.tolist(),
            key="prediction_text_columns"
        )

        # ====================================================
        # VALIDATION
        # ====================================================

        if not text_columns:

            st.warning(
                "Select at least one text column",
                icon=MATERIAL_ICONS["warning"]
            )

        # ====================================================
        # RETURN
        # ====================================================

        base_filename = (
            selected_dataset_name
            .split(".")[0]
        )

        return {

            "selected_dataset_name":
                selected_dataset_name,

            "base_filename":
                base_filename,

            "df":
                df_prediction,

            "text_columns":
                text_columns
        }