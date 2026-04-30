"""
Training Engine UI

Features:
---------
- Select dataset
- Choose algorithm (LR / NN ready)
- Train model
- Show metrics
- Save model (versioned)
"""

import streamlit as st
import pandas as pd

from apps.training_studio.core.dataset_manager import get_datasets
from apps.training_studio.core.training_engine import train_model
from shared.config.constants import LABELS


# ============================================================
# MAIN SCREEN
# ============================================================

def render_training_screen():

    st.title("🧠 Model Training Studio")

    col1, col2 = st.columns([1, 2])

    # ========================================================
    # LEFT PANEL — CONFIGURATION
    # ========================================================
    with col1:
        st.subheader("Configuration")

        datasets = get_datasets()

        if not datasets:
            st.warning("No datasets available")
            return

        df_meta = pd.DataFrame(datasets)
        df_active = df_meta[df_meta["status"] == "active"].reset_index(drop=True)

        if df_active.empty:
            st.warning("No active datasets")
            return

        # Dataset selection
        selected_idx = st.selectbox(
            "Select Dataset",
            options=df_active.index,
            format_func=lambda i: df_active.loc[i, "name"]
        )

        selected_dataset = df_active.loc[selected_idx]

        # Algorithm selection
        algo = st.selectbox(
            "Algorithm",
            options=["Logistic Regression", "Neural Network", "Transformer"],
        )

        # Parameters (simple for now)
        threshold = st.slider("Confidence Threshold", 0.1, 0.9, 0.5)

        train_clicked = st.button("🚀 Train Model")

    # ========================================================
    # RIGHT PANEL — RESULTS
    # ========================================================
    with col2:
        st.subheader("Training Output")

        if train_clicked:

            with st.spinner("Training model..."):

                results = train_model(
                    dataset_path=selected_dataset["file_path"],
                    algorithm=algo,
                    threshold=threshold
                )

            # -------------------------
            # Metrics
            # -------------------------
            colA, colB, colC = st.columns(3)

            colA.metric("Accuracy", f"{results['accuracy']*100:.1f}%")
            colB.metric("Precision", f"{results['precision']*100:.1f}%")
            colC.metric("Recall", f"{results['recall']*100:.1f}%")

            # -------------------------
            # Confusion Matrix
            # -------------------------
            st.markdown("### Confusion Matrix")
            st.write(results["confusion_matrix"])

            # -------------------------
            # Save Model
            # -------------------------
            if st.button("💾 Save Model"):
                results["save_model"]()
                st.success("Model saved successfully")