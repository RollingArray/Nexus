import streamlit as st
import pandas as pd

from shared.ui.components.section_title import (
    section_title
)


# ============================================================
# PREDICTION DATASET UPLOAD
# ============================================================

def render_prediction_upload():

    with st.container(border=True):

        section_title(
            "📂 Prediction Dataset",
            "Upload datasets for runtime AI classification."
        )

        # ====================================================
        # FILE UPLOAD
        # ====================================================

        uploaded_files = st.file_uploader(
            "Upload CSV / Excel files",
            type=["csv", "xlsx"],
            accept_multiple_files=True,
            key="prediction_upload"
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

                    df_temp = pd.read_excel(
                        file
                    )

                else:

                    df_temp = pd.read_csv(
                        file
                    )

                # Add source tracking
                df_temp["Source File"] = (
                    file.name
                )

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

        df_prediction = pd.concat(
            dfs,
            ignore_index=True
        )

        # ====================================================
        # PREVIEW
        # ====================================================

        st.markdown("### 👀 Dataset Preview")

        st.dataframe(
            df_prediction.head(),
            use_container_width=True
        )

        # ====================================================
        # DATASET SUMMARY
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

        st.markdown(
            "### 🧩 Configure Text Columns"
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
                "Select at least one text column"
            )

        # ====================================================
        # RETURN
        # ====================================================

        return {

            "df":
                df_prediction,

            "text_columns":
                text_columns
        }