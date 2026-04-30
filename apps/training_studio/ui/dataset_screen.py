"""
Dataset Studio UI
"""

import streamlit as st
import pandas as pd

from shared.preprocessing.validator import validate_dataset
from apps.training_studio.core.dataset_manager import (
    register_dataset,
    get_datasets
)


def render_dataset_screen():
    st.title("📂 Dataset Studio")

    col1, col2 = st.columns([1, 2])

    # -----------------------------
    # Upload Panel
    # -----------------------------
    with col1:
        st.subheader("Upload Dataset")

        file = st.file_uploader("Upload Excel", type=["xlsx"])

        if file:
            df = pd.read_excel(file)

            missing = validate_dataset(df)

            if missing:
                st.error(f"Missing columns: {missing}")
                return

            st.success("Dataset valid")

            st.dataframe(df.head(), use_container_width=True)

            if st.button("Save Dataset"):
                record = register_dataset(file, df)
                st.success(f"Saved {record['name']} v{record['version']}")

    # -----------------------------
    # Dataset Registry
    # -----------------------------
    with col2:
        st.subheader("Dataset Registry")

        datasets = get_datasets()

        if datasets:
            st.dataframe(pd.DataFrame(datasets), use_container_width=True)
        else:
            st.info("No datasets available")