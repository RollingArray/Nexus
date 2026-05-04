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

def render_model_registry_screen():

    st.title("📦 Model Registry")

    registry = load_registry()

    if not registry:
        st.info("No models available")
        return

    df = pd.DataFrame(registry)
    df = df.sort_values(by="accuracy", ascending=False).reset_index(drop=True)

    active_model = get_active_model()

    # ========================================================
    # MODEL LIST
    # ========================================================
    st.markdown("### 📋 Available Models")

    for idx, row in df.iterrows():

        with st.container():

            c1, c2, c3, c4, c5, c6 = st.columns([3, 2, 2, 2, 2, 2])

            c1.write(row["model_id"])
            c2.write(row["algorithm"])
            c3.write(f"{row['accuracy']*100:.2f}%")
            c4.write(row["created_at"])

            # Active
            if row.get("is_active"):
                c5.success("ACTIVE")
            else:
                if c5.button("Set Active", key=f"active_{idx}"):
                    set_active_model(row["model_id"])
                    st.rerun()

            # View
            if c6.button("View", key=f"view_{idx}"):
                st.session_state["selected_model"] = row["path"]

    # ========================================================
    # MODEL SELECTION
    # ========================================================
    st.markdown("### ⚖️ Compare Models")

    model_options = df["model_id"].tolist()

    if len(model_options) < 2:
        st.info("Need at least 2 models")
        return

    colA, colB = st.columns(2)

    with colA:
        model_a = st.selectbox("Model A", model_options, key="model_a")

    with colB:
        model_b = st.selectbox("Model B", model_options, key="model_b")

    def get_model_path(mid):
        return df[df["model_id"] == mid].iloc[0]["path"]

    meta_a = load_metadata(get_model_path(model_a))
    meta_b = load_metadata(get_model_path(model_b))

    if not meta_a or not meta_b:
        st.error("Unable to load model metadata")
        return

    # ========================================================
    # SIDE BY SIDE COMPARISON
    # ========================================================
    st.markdown("---")

    colA, colB = st.columns(2)

    # ===========================
    # LEFT MODEL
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

    # ===========================
    # RIGHT MODEL
    # ===========================
    with colB:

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