import streamlit as st
import pandas as pd
import json
import os

from shared.config.constants import MODEL_REGISTRY_PATH


# ============================================================
# LOAD REGISTRY
# ============================================================
def load_registry():
    if not os.path.exists(MODEL_REGISTRY_PATH):
        return []
    with open(MODEL_REGISTRY_PATH, "r") as f:
        return json.load(f)


# ============================================================
# LOAD METADATA
# ============================================================
def load_metadata(model_path):
    meta_path = os.path.join(model_path, "metadata.json")
    if not os.path.exists(meta_path):
        return None
    with open(meta_path, "r") as f:
        return json.load(f)


# ============================================================
# SAVE ACTIVE MODEL
# ============================================================
def set_active_model(model_id):
    with open("storage/metadata/active_model.json", "w") as f:
        json.dump({"active_model": model_id}, f)


def get_active_model():
    path = "storage/metadata/active_model.json"
    if not os.path.exists(path):
        return None
    with open(path, "r") as f:
        return json.load(f).get("active_model")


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

    # Sort best → worst
    df = df.sort_values(by="accuracy", ascending=False).reset_index(drop=True)

    active_model = get_active_model()

    st.markdown("### 📋 Available Models")

    # ========================================================
    # MODEL LIST
    # ========================================================
    for idx, row in df.iterrows():

        with st.container():

            c1, c2, c3, c4, c5, c6 = st.columns([3, 2, 2, 2, 2, 2])

            c1.write(row["model_id"])
            c2.write(row["algorithm"])
            c3.write(f"{row['accuracy']*100:.2f}%")
            c4.write(row["created_at"])

            # Active badge
            if row["model_id"] == active_model:
                c5.success("ACTIVE")
            else:
                if c5.button("Set Active", key=f"active_{idx}"):
                    set_active_model(row["model_id"])
                    st.rerun()

            # View button
            if c6.button("View", key=f"view_{idx}"):
                st.session_state["selected_model"] = row["path"]

    # ========================================================
    # MODEL DETAILS
    # ========================================================
    if "selected_model" in st.session_state:

        st.markdown("---")
        st.markdown("## 📊 Model Details")

        metadata = load_metadata(st.session_state["selected_model"])

        if not metadata:
            st.error("Metadata not found")
            return

        # -----------------------
        # Metrics
        # -----------------------
        st.markdown("### 📈 Performance")

        c1, c2, c3 = st.columns(3)
        c1.metric("Accuracy", f"{metadata['metrics']['accuracy']*100:.1f}%")
        c2.metric("Precision", f"{metadata['metrics']['precision']*100:.1f}%")
        c3.metric("Recall", f"{metadata['metrics']['recall']*100:.1f}%")

        # -----------------------
        # Training Data
        # -----------------------
        st.markdown("### 📂 Training Data")
        st.json(metadata.get("training_data", {}))

        # -----------------------
        # Params
        # -----------------------
        colA, colB = st.columns(2)

        with colA:
            st.markdown("### ⚙️ Model Params")
            st.json(metadata.get("model_params", {}))

        with colB:
            st.markdown("### 🔤 Vectorizer Params")
            st.json(metadata.get("vectorizer_params", {}))

        # -----------------------
        # Decision Info
        # -----------------------
        st.markdown("### 🎯 Decision Recommendation")
        st.json(metadata.get("decision_recommendation", {}))

        # -----------------------
        # Feature Space
        # -----------------------
        st.markdown("### 🧠 Feature Space")
        st.write(f"Vocab Size: {metadata['feature_space']['vocab_size']}")