"""
Training Engine UI

Features:
---------
- Select Tech & Non-Tech datasets separately
- Combine datasets for training
- Hyperparameter tuning (LR)
- Train model
- Show metrics + diagnostics (Plotly)
- Save model
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

from apps.training_studio.core.dataset_manager import get_datasets
from apps.training_studio.core.training_engine import train_model
from shared.config.constants import LABEL_ORDER, LABELS
from apps.training_studio.ui.components.metrics import render_metrics
from apps.training_studio.ui.components.confusion_matrix import render_confusion_matrix
from apps.training_studio.ui.components.roc_curve import render_roc_curve
from apps.training_studio.ui.components.pr_curve import render_pr_curve
from apps.training_studio.ui.components.feature_importance import render_feature_importance
from apps.training_studio.ui.components.confidence_distribution import render_confidence_distribution
from apps.training_studio.ui.components.confidence_bands import render_confidence_bands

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

        if "status" not in df_meta.columns:
            df_meta["status"] = "active"

        df_active = df_meta[df_meta["status"] == "active"].reset_index(drop=True)

        if df_active.empty:
            st.warning("No active datasets")
            return

        # -------------------------------
        # Split by type
        # -------------------------------
        tech_datasets = df_active[df_active["type"] == "tech"]
        nontech_datasets = df_active[df_active["type"] == "nontech"]

        if tech_datasets.empty:
            st.error("No Tech datasets available")
            return

        if nontech_datasets.empty:
            st.error("No Non-Tech datasets available")
            return

        # -------------------------------
        # Dataset selection
        # -------------------------------
        tech_idx = st.selectbox(
            "Select Tech Data Dataset",
            options=tech_datasets.index,
            format_func=lambda i: tech_datasets.loc[i]["display_name"]
        )

        nontech_idx = st.selectbox(
            "Select Non-Tech Dataset",
            options=nontech_datasets.index,
            format_func=lambda i: nontech_datasets.loc[i]["display_name"]
        )

        selected_tech = tech_datasets.loc[tech_idx]
        selected_nontech = nontech_datasets.loc[nontech_idx]

        # -------------------------------
        # Load data
        # -------------------------------
        df_tech = pd.read_excel(selected_tech["file_path"])
        df_nontech = pd.read_excel(selected_nontech["file_path"])

        df_tech["Tag"] = LABELS["NEG"]
        df_nontech["Tag"] = LABELS["POS"]

        df_combined = pd.concat([df_tech, df_nontech], ignore_index=True)

        # -------------------------------
        # Summary
        # -------------------------------
        st.markdown("### 📊 Training Data Summary")

        c1, c2 = st.columns(2)
        c1.metric("Tech Records", len(df_tech))
        c2.metric("Non-Tech Records", len(df_nontech))

        # -------------------------------
        # Algorithm
        # -------------------------------
        algo = st.selectbox(
            "Algorithm",
            ["Logistic Regression"]
        )

        # -------------------------------
        # Hyperparameters
        # -------------------------------
        st.markdown("### ⚙️ Hyperparameters")

        # -------------------------------
        # Model Controls
        # -------------------------------
        C = st.slider(
            "Regularization Strength (C)",
            0.01, 10.0, 1.0,
            help="Controls model flexibility. Lower = simpler model (less overfitting), Higher = more complex."
        )

        max_iter = st.slider(
            "Max Iterations",
            100, 2000, 1000,
            help="Maximum steps for model training. Increase if training doesn’t converge."
        )

        solver = st.selectbox(
            "Solver",
            ["liblinear", "lbfgs"],
            help="Optimization method. liblinear = stable for small/imbalanced data, lbfgs = faster for larger datasets."
        )

        class_weight = st.selectbox(
            "Class Weight",
            ["balanced", "none"],
            help="Handles imbalance. 'balanced' gives more importance to rare class (Tech Data)."
        )

        # -------------------------------
        # Text Vectorization
        # -------------------------------
        max_features = st.slider(
            "Max Features",
            1000, 10000, 3000,
            help="Number of words used by the model. Higher = more detail, but can introduce noise."
        )

        min_df = st.slider(
            "Min Document Frequency",
            1, 10, 2,
            help="Ignores rare words. Higher value removes noise but may lose useful signals."
        )

        ngram = st.selectbox(
            "N-gram Range",
            ["(1,1)", "(1,2)", "(1,3)"],
            help="Word combinations used. (1,2) captures phrases and usually performs best."
        )

        use_stopwords = st.checkbox(
            "Remove Stop Words",
            value=True,
            help="Removes common words like 'the', 'is'. Disable if domain terms matter."
        )

        # -------------------------------
        # Train Button
        # -------------------------------
        train_clicked = st.button("🚀 Train Model")

    # ========================================================
    # RIGHT PANEL — RESULTS
    # ========================================================
    with col2:
        st.subheader("Training Output")
        st.divider()

        if train_clicked:

            if df_combined["Tag"].nunique() < 2:
                st.error("Training requires both classes")
                return

            with st.spinner("Training model..."):

                ngram_map = {
                    "(1,1)": (1,1),
                    "(1,2)": (1,2),
                    "(1,3)": (1,3)
                }

                class_weight_value = None if class_weight == "none" else "balanced"

                st.session_state["training_results"] = train_model(
                    df=df_combined,
                    algorithm=algo,
                    params={
                        "C": C,
                        "max_iter": max_iter,
                        "solver": solver,
                        "class_weight": class_weight_value,
                        "max_features": max_features,
                        "min_df": min_df,
                        "ngram_range": ngram_map[ngram],
                        "use_stopwords": use_stopwords
                    },
                    dataset_info={
                        "tech_dataset": selected_tech["display_name"],
                        "nontech_dataset": selected_nontech["display_name"]
                    }
                )
        
        # GET RESULTS              
        results = st.session_state.get("training_results")

        # RENDER OUTPUT (persistent)
        if results:
            st.success("Model trained successfully")
            
            # -------------------------
            # Metrics & Plots
            # -------------------------
            render_metrics(results)
            render_confusion_matrix(results["confusion_matrix"])
            render_roc_curve(results["plots"]["roc"])
            render_pr_curve(results["plots"]["pr"])
            render_feature_importance(results["plots"]["features"])
            render_confidence_distribution(results["plots"]["probabilities"])
            render_confidence_bands(results["plots"]["confidence_bands"])

            # -------------------------
            # Save Model
            # -------------------------
            with st.container():
                if st.button("💾 Save Model"):
                    paths = results["save_model"]()

                    st.success("Model saved successfully")
                    st.caption(f"Model Saved at folder: {paths['model_dir']}")
                    st.button("Go to Model Registry", on_click=lambda: st.session_state.update({"page": "Model Registry"}))     
        else:
            st.info("No output available")