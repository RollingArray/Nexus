import streamlit as st
import pandas as pd
import json
import os

from shared.config.constants import MODEL_REGISTRY_PATH

# ✅ Reusable components
from apps.training_studio.ui.components.metrics import render_metrics
from apps.training_studio.ui.components.confusion_matrix import render_confusion_matrix
from apps.training_studio.ui.components.roc_curve import render_roc_curve
from apps.training_studio.ui.components.pr_curve import render_pr_curve
from apps.training_studio.ui.components.feature_importance import render_feature_importance
from apps.training_studio.ui.components.confidence_distribution import render_confidence_distribution
from apps.training_studio.ui.components.confidence_bands import render_confidence_bands
from shared.config.storage import save_json


# ============================================================
# LOADERS
# ============================================================

def load_registry():
    if not os.path.exists(MODEL_REGISTRY_PATH):
        return []
    with open(MODEL_REGISTRY_PATH, "r") as f:
        return json.load(f)


def load_metadata(model_path):
    meta_path = os.path.join(model_path, "metadata.json")
    if not os.path.exists(meta_path):
        return None
    with open(meta_path, "r") as f:
        return json.load(f)


# ============================================================
# ACTIVE MODEL
# ============================================================

def set_active_model(model_id):
    registry = load_registry()
    for model in registry:
        model["is_active"] = (model["model_id"] == model_id)
    save_json(MODEL_REGISTRY_PATH, registry)

def get_active_model():
    registry = load_registry()
    for model in registry:
        if model.get("is_active"):
            return model["model_id"]
    return None


# ============================================================
# MAIN UI
# ============================================================

def update_model_a():
    st.session_state["model_a"] = st.session_state["model_a_widget"]

def update_model_b():
    st.session_state["model_b"] = st.session_state["model_b_widget"]

def render_model_registry_screen():

    st.title("📦 Model Registry")

    registry = load_registry()

    if not registry:
        st.info("No models available")
        return

    df = pd.DataFrame(registry)
    df = df.sort_values(by="accuracy", ascending=False).reset_index(drop=True)

    # Initialize active model in session state
    if "active_model" not in st.session_state:
        st.session_state["active_model"] = get_active_model()

    active_model = st.session_state["active_model"]

    # ========================================================
    # MODEL LIST
    # ========================================================
    st.markdown("### 📋 Available Models")

    # ===========================
    # HEADER ROW
    # ===========================
    header = st.columns([5, 2, 2, 2, 2])

    header[0].markdown("**Model ID**")
    header[1].markdown("**Algorithm**")
    header[2].markdown("**Accuracy**")
    header[3].markdown("**Created At**")
    header[4].markdown("**Status / Action**")

    # Row separator
    st.markdown(
        "<div style='height: 1px; background-color: #444; width: 100%;'></div>",
        unsafe_allow_html=True
    )

    # ===========================
    # DATA ROWS
    # ===========================
    for idx, row in df.iterrows():

        cols = st.columns([5, 2, 2, 2, 2])

        cols[0].write(row["model_id"])
        cols[1].write(row["algorithm"])
        cols[2].write(f"{row['accuracy']*100:.2f}%")
        cols[3].write(row["created_at"])

        # Active / Action
        if row.get("is_active"):
            cols[4].markdown("<span style='color:#00c853;'>🟢 ACTIVE</span>", unsafe_allow_html=True)
        else:
            if cols[4].button("Set Active", key=f"active_{idx}"):
                set_active_model(row["model_id"])
                st.session_state["active_model"] = row["model_id"]
                st.rerun()

        # Row separator
        st.markdown(
            "<div style='height: 1px; background-color: #444; width: 100%;'></div>",
            unsafe_allow_html=True
        )

    # ========================================================
    # MODEL SELECTION
    # ========================================================
    st.markdown("### ⚖️ Compare Models")

    model_options = df["model_id"].tolist()

    # Helper FIRST (move it up)
    def get_model_path(mid):
        return df[df["model_id"] == mid].iloc[0]["path"]

    colA, colB = st.columns(2)

    with colA:
        # Initialize selection if not set
        if "model_a" not in st.session_state:
            st.session_state["model_a"] = model_options[0]

        # Model A dropdown
        model_a = st.selectbox(
            "Model A",
            model_options,
            index=0,
            key="model_a_widget",
            on_change=update_model_a
        )

        # Update session state
        st.session_state["model_a"] = model_a

    with colB:
        # Model B dropdown (with default option)
        if "model_a" not in st.session_state:
            st.session_state["model_a"] = model_options[0]

        # Model B options (exclude Model A)
        model_b = st.selectbox(
            "Model B",
            ["-- Select Model --"] + model_options,
            index=0,
            key="model_b_widget",
            on_change=update_model_b
        )

        # Update session state
        st.session_state["model_a"] = model_a

    # -------------------------
    # Load Model A (always)
    # -------------------------
    meta_a = load_metadata(get_model_path(model_a))

    # -------------------------
    # Load Model B (only if selected)
    # -------------------------
    meta_b = None

    if model_b != "-- Select Model --":
        meta_b = load_metadata(get_model_path(model_b))

    # -------------------------
    # Validation
    # -------------------------
    if not meta_a:
        st.error("Failed to load Model A")
        return

    if model_a == model_b:
        st.warning("Select a different model for comparison")

    # ========================================================
    # SIDE BY SIDE COMPARISON
    # ========================================================
    st.markdown("---")

    colA, colB = st.columns(2)

    # ===========================
    # MODEL A
    # ===========================
    with colA:

        st.markdown(f"## 🅰️ {model_a}")

        render_metrics(meta_a["metrics"])

        plots = meta_a.get("diagnostics")

        if plots:
            if "confusion_matrix" in plots:
                render_confusion_matrix(plots["confusion_matrix"])

            if "roc" in plots:
                roc = plots["roc"]
                render_roc_curve((roc["fpr"], roc["tpr"], roc["auc"]))

            if "pr" in plots:
                pr = plots["pr"]
                render_pr_curve((pr["precision"], pr["recall"]))

            if "features" in plots:
                render_feature_importance(plots["features"])

            if "confidence_bands" in plots:
                render_confidence_bands(plots["confidence_bands"])
        else:
            st.info("No diagnostics available")

        with st.expander("📊 Model Details"):
            st.markdown("### 📂 Training Data")
            st.json(meta_a.get("training_data", {}))

            c1, c2 = st.columns(2)
            c1.markdown("### ⚙️ Model Params")
            c1.json(meta_a.get("model_params", {}))

            c2.markdown("### 🔤 Vectorizer Params")
            c2.json(meta_a.get("vectorizer_params", {}))


    # ===========================
    # MODEL B
    # ===========================
    with colB:

        if not meta_b:
            st.info("Select a model to compare")
        else:

            st.markdown(f"## 🅱️ {model_b}")

            render_metrics(meta_b["metrics"])

            plots = meta_b.get("diagnostics")

            if plots:
                if "confusion_matrix" in plots:
                    render_confusion_matrix(plots["confusion_matrix"])

                if "roc" in plots:
                    roc = plots["roc"]
                    render_roc_curve((roc["fpr"], roc["tpr"], roc["auc"]))

                if "pr" in plots:
                    pr = plots["pr"]
                    render_pr_curve((pr["precision"], pr["recall"]))

                if "features" in plots:
                    render_feature_importance(plots["features"])

                if "confidence_bands" in plots:
                    render_confidence_bands(plots["confidence_bands"])
            else:
                st.info("No diagnostics available")

            with st.expander("📊 Model Details"):
                st.markdown("### 📂 Training Data")
                st.json(meta_b.get("training_data", {}))

                c1, c2 = st.columns(2)
                c1.markdown("### ⚙️ Model Params")
                c1.json(meta_b.get("model_params", {}))

                c2.markdown("### 🔤 Vectorizer Params")
                c2.json(meta_b.get("vectorizer_params", {}))