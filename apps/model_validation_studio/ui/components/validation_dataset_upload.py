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
# VALIDATION DATASET UPLOAD
# ============================================================

def render_validation_dataset_upload():

    with st.container(border=True):

        render_section_title(
            "External Validation Dataset",
            "Upload already classified ground-truth datasets to validate real-world model safety."
        )

        # ====================================================
        # FILE UPLOAD
        # ====================================================

        uploaded_files = st.file_uploader(
            "Please upload an Excel (.xlsx) / CSV file. All other file types will be rejected.",
            type=["csv", "xlsx"],
            accept_multiple_files=True,
            key="validation_upload"
        )

        if not uploaded_files:
            return None

        # ====================================================
        # LOAD FILES
        # ====================================================

        dfs = []

        for file in uploaded_files:

            try:

                if file.name.endswith(".xlsx"):
                    df_temp = pd.read_excel(file)

                else:
                    df_temp = pd.read_csv(file)

                dfs.append(df_temp)

            except Exception as e:

                st.error(
                    f"Error reading {file.name}: {e}",
                    icon=MATERIAL_ICONS["error"]
                )

        if not dfs:
            return None

        # ====================================================
        # COMBINE DATASETS
        # ====================================================

        df_validation = pd.concat(
            dfs,
            ignore_index=True
        )

        # ====================================================
        # PREVIEW
        # ====================================================

        render_subsection_title(

            title="Dataset Preview",

            description="""
            Review uploaded records before running validation.
            """,
        )

        st.dataframe(
            df_validation.head(),
            use_container_width=True
        )

        # ====================================================
        # DATASET CONFIG
        # ====================================================

        render_subsection_title(

            title="Configure Dataset",

            description="""
            Select the target column and validation settings.
            """,
        )

        text_cols = st.multiselect(
            "Select Text Columns",
            df_validation.columns.tolist(),
            key="validation_text_cols"
        )

        target_col = st.selectbox(
            "Select Label Column",
            df_validation.columns.tolist(),
            key="validation_target_col"
        )

        # ====================================================
        # RETURN
        # ====================================================

        return {

            "df": df_validation,

            "text_cols": text_cols,

            "target_col": target_col,

            "dataset_files": [

                file.name

                for file in uploaded_files
            ]
        }
