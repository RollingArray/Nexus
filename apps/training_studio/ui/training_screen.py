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
        # Decision Layer (MOST IMPORTANT)
        # -------------------------------
        threshold = st.slider(
            "Auto Decision Threshold",
            0.3, 0.95, 0.65,
            help="Confidence needed to auto-classify as 'No Tech Data'. Higher = safer but fewer automations."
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

                st.session_state["training_results"] = train_model(
                    df=df_combined,
                    algorithm=algo,
                    params={
                        "C": C,
                        "max_iter": max_iter,
                        "solver": solver
                    },
                    dataset_info={
                        "tech_dataset": selected_tech["display_name"],
                        "nontech_dataset": selected_nontech["display_name"]
                    }
                )
        else:
            st.info("No output available")

        # GET RESULTS              
        results = st.session_state.get("training_results")

        # RENDER OUTPUT (persistent)
        if results:
            # -------------------------
            # Metrics
            # -------------------------
            with st.container():
                c1, c2, c3 = st.columns(3)

                c1.metric("Accuracy", f"{results['accuracy']*100:.1f}%")
                c2.metric("Precision", f"{results['precision']*100:.1f}%")
                c3.metric("Recall", f"{results['recall']*100:.1f}%")
                st.divider()
            # -------------------------
            # Confusion Matrix
            # -------------------------
            with st.container():
                st.markdown("### Confusion Matrix")

                cm = np.array(results["confusion_matrix"])
                total = cm.sum()

                # -------------------------
                # Build % + labels
                # -------------------------
                percent = (cm / total) * 100

                cell_text = [
                    [
                        f"{cm[0][0]}<br>({percent[0][0]:.1f}%)<br>NoTech → NoTech (Safe automation)",
                        f"{cm[0][1]}<br>({percent[0][1]:.1f}%)<br>NoTech → Tech (Lost automation opportunity)",
                    ],
                    [
                        f"{cm[1][0]}<br>({percent[1][0]:.1f}%)<br>Tech → NoTech (Risk: wrong automation)",
                        f"{cm[1][1]}<br>({percent[1][1]:.1f}%)<br>Tech → Tech (Correct review)",
                    ]
                ]

                # -------------------------
                # Discrete color map (no gradient)
                # -------------------------
                # 1 = good (green), 2 = warning (yellow), 3 = bad (red)
                color_map = np.array([
                    [1, 2],   # Row 0: NoTech
                    [3, 1]    # Row 1: Tech
                ])

                colorscale = [
                    [0.0, "#06a004"],   # green
                    [0.33, "#06a004"],
                    [0.34, "#be9902"],  # yellow
                    [0.66, "#be9902"],
                    [0.67, "#ce1905"],  # red
                    [1.0, "#ce1905"]
                ]

                # -------------------------
                # Plot
                # -------------------------
                fig = go.Figure(data=go.Heatmap(
                    z=color_map,
                    x=LABEL_ORDER,
                    y=LABEL_ORDER,
                    text=cell_text,
                    texttemplate="%{text}",
                    textfont={"size": 14, "color": "white"},
                    colorscale=colorscale,
                    showscale=False
                ))

                fig.update_layout(
                    xaxis_title="Predicted →",
                    yaxis_title="Actual ↓",
                    template="plotly_dark",
                    height=400
                )

                # IMPORTANT (keep this)
                fig.update_yaxes(autorange="reversed")

                st.plotly_chart(fig, use_container_width=True)
                
                st.divider()

            # -------------------------
            # ROC Curve
            # -------------------------
            with st.container():
                st.markdown("### ROC Curve")

                fpr, tpr, roc_auc = results["plots"]["roc"]

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=fpr, y=tpr, mode="lines",
                                            name=f"AUC = {roc_auc:.2f}"))

                fig.update_layout(
                    xaxis_title="False Positive Rate",
                    yaxis_title="True Positive Rate",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)
                st.divider()

            # -------------------------
            # Precision-Recall Curve
            # -------------------------
            with st.container():
                st.markdown("### Precision-Recall Curve")

                precision_vals, recall_vals = results["plots"]["pr"]

                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=recall_vals,
                    y=precision_vals,
                    mode="lines"
                ))

                fig.update_layout(
                    xaxis_title="Recall",
                    yaxis_title="Precision",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)
                st.divider()

            # -------------------------
            # Feature Importance
            # -------------------------
            with st.container():
                st.markdown("### Top Drivers of Model Decisions")

                features = results.get("plots", {}).get("features", {})

                colA, colB = st.columns(2)

                with colA:
                    st.markdown("#### Drives 'No Tech Data'")

                    data = features.get("drives_nontech", [])

                    if data:
                        st.dataframe(
                            pd.DataFrame(data, columns=["Word", "Impact"]),
                            use_container_width=True
                        )
                    else:
                        st.info("No signals available")

                with colB:
                    st.markdown("#### Drives 'Tech Data'")

                    data = features.get("drives_tech", [])

                    if data:
                        st.dataframe(
                            pd.DataFrame(data, columns=["Word", "Impact"]),
                            use_container_width=True
                        )
                    else:
                        st.info("No signals available")
                st.divider()
            
            # -------------------------
            # Threshold Trade-off
            # -------------------------
            with st.container():
                st.markdown("### Threshold Trade-off")

                thresholds, coverage, precision_vals = results["plots"]["threshold_curve"]

                fig = go.Figure()

                fig.add_trace(go.Scatter(
                    x=thresholds,
                    y=coverage,
                    mode="lines+markers",
                    name="Coverage"
                ))

                fig.add_trace(go.Scatter(
                    x=thresholds,
                    y=precision_vals,
                    mode="lines+markers",
                    name="Precision"
                ))

                fig.update_layout(
                    xaxis_title="Threshold",
                    yaxis_title="Score",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)
                st.divider()

            # -------------------------
            # Confidence Distribution
            # -------------------------
            with st.container():
                st.markdown("### Confidence Distribution")

                probs = results["plots"]["probabilities"]

                fig = go.Figure()

                fig.add_trace(go.Histogram(x=probs, nbinsx=20))

                fig.update_layout(
                    xaxis_title="Confidence",
                    yaxis_title="Count",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)
                st.divider()

            # -------------------------
            # Confidence Bands
            # -------------------------
            with st.container():
                st.markdown("### Confidence Bands")

                bands = results["plots"]["confidence_bands"]

                fig = go.Figure(data=[
                    go.Bar(x=list(bands.keys()), y=list(bands.values()))
                ])

                fig.update_layout(
                    xaxis_title="Confidence Range",
                    yaxis_title="Count",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)
                st.divider()

            # -------------------------
            # Save Model
            # -------------------------
            with st.container():
                if st.button("💾 Save Model"):
                    paths = results["save_model"]()

                    st.success("Model saved successfully")
                    st.caption(f"Model Saved at folder: {paths['model_dir']}")