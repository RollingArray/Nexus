import streamlit as st
import pandas as pd

from apps.training_studio.ui.components.section_title import (
    section_title
)


# ============================================================
# VALIDATION DATASET UPLOAD
# ============================================================

def render_validation_dataset_upload():

    with st.container(border=True):

        section_title(
            "📂 External Validation Dataset",
            "Upload already classified ground-truth datasets to validate real-world model safety."
        )

        # ====================================================
        # FILE UPLOAD
        # ====================================================

        uploaded_files = st.file_uploader(
            "Upload CSV / Excel files",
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
                    f"Error reading {file.name}: {e}"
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

        st.markdown("### Preview")

        st.dataframe(
            df_validation.head(),
            use_container_width=True
        )

        # ====================================================
        # DATASET CONFIG
        # ====================================================

        st.markdown("### 🧩 Configure Dataset")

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
            "target_col": target_col
        }
