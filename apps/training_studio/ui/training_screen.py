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

        colA, colB = st.columns(2)

        with colA:
            C = st.slider("Regularization (C)", 0.01, 10.0, 1.0)

        with colB:
            max_iter = st.slider("Max Iterations", 100, 2000, 1000)

        solver = st.selectbox("Solver", ["lbfgs", "liblinear"])

        train_clicked = st.button("🚀 Train Model")

    # ========================================================
    # RIGHT PANEL — RESULTS
    # ========================================================
    with col2:
        st.subheader("Training Output")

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

        # GET RESULTS              
        results = st.session_state.get("training_results")

        # RENDER OUTPUT (persistent)
        if results:
            # -------------------------
            # Metrics
            # -------------------------
            c1, c2, c3 = st.columns(3)

            c1.metric("Accuracy", f"{results['accuracy']*100:.1f}%")
            c2.metric("Precision", f"{results['precision']*100:.1f}%")
            c3.metric("Recall", f"{results['recall']*100:.1f}%")

            # -------------------------
            # Confusion Matrix
            # -------------------------
            
            st.markdown("### Confusion Matrix")
            cm = results["confusion_matrix"]

            # -------------------------
            # BUILD SUMMARY
            # -------------------------
            total = sum(sum(row) for row in cm)

            summary_df = pd.DataFrame({
                "Category": [
                    "Correct Automation",
                    "Wrong Automation",
                    "Missed Automation",
                    "Correct Review"
                ],
                "Meaning": [
                    "NoTech → NoTech (Safe automation)",
                    "Tech → NoTech (Risk: wrong automation)",
                    "NoTech → Tech (Lost automation opportunity)",
                    "Tech → Tech (Correct manual handling)"
                ],
                "Count": [
                    cm[0][0],  # Correct Auto
                    cm[1][0],  # Wrong Auto
                    cm[0][1],  # Missed Auto
                    cm[1][1],  # Correct Review
                ]
            })

            # -------------------------
            # ADD PERCENTAGE
            # -------------------------
            summary_df["%"] = summary_df["Count"].apply(
                lambda x: f"{(x / total) * 100:.2f}%"
            )

            # -------------------------
            # DISPLAY
            # -------------------------
            for _, row in summary_df.iterrows():
    
                if row["Category"] == "Wrong Automation":
                    st.error(f"""
            🚨 **{row['Category']}**  
            {row['Meaning']}  
            **Count:** {row['Count']} | **%:** {row['%']}
            """)
                elif row["Category"] == "Missed Automation":
                    st.warning(f"""
            ⚠️ **{row['Category']}**  
            {row['Meaning']}  
            **Count:** {row['Count']} | **%:** {row['%']}
            """)
                else:
                    st.success(f"""
            ✅ **{row['Category']}**  
            {row['Meaning']}  
            **Count:** {row['Count']} | **%:** {row['%']}
            """)

            # -------------------------
            # PLOTLY VISUALS
            # -------------------------
            fig = go.Figure(data=go.Heatmap(
                z=cm,
                x=LABEL_ORDER,   # Predicted
                y=LABEL_ORDER,   # Actual
                text=cm,
                texttemplate="%{text}",
                textfont={"size": 14},
                colorscale="Blues"
            ))

            fig.update_layout(
                xaxis_title="Predicted",
                yaxis_title="Actual",
                template="plotly_dark",
                height=400
            )

            fig.update_yaxes(autorange="reversed")

            st.plotly_chart(fig, use_container_width=True)

            # -------------------------
            # ROC Curve
            # -------------------------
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

            # -------------------------
            # Precision-Recall Curve
            # -------------------------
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

            # -------------------------
            # Feature Importance
            # -------------------------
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
            
            # -------------------------
            # Threshold Trade-off
            # -------------------------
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

            # -------------------------
            # Confidence Distribution
            # -------------------------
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

            # -------------------------
            # Confidence Bands
            # -------------------------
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

            # -------------------------
            # Save Model
            # -------------------------
            if st.button("💾 Save Model"):
                paths = results["save_model"]()

                st.success("Model saved successfully")
                st.caption(f"Model Saved at folder: {paths['model_dir']}")