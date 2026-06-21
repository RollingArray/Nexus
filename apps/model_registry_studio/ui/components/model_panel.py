import streamlit as st

from shared.config.constants import MATERIAL_ICONS
from shared.ui.components.metrics import render_metrics
from shared.ui.components.confusion_matrix import render_confusion_matrix
from shared.ui.components.roc_curve import render_roc_curve
from shared.ui.components.pr_curve import render_pr_curve
from shared.ui.components.feature_importance import render_feature_importance
from shared.ui.components.confidence_bands import render_confidence_bands

def render_model_panel(model_name, metadata):

    if not metadata:
        st.info(
            "No model selected",
            icon=MATERIAL_ICONS["info"]
        )
        return

    with st.container(border=True):
        st.markdown(f"#### 🧠 {model_name}")

        render_metrics(metadata["metrics"])

        plots = metadata.get("diagnostics")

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

        with st.expander("⚙️ Model Details"):
            st.markdown("##### ➤ Training Data")
            st.json(metadata.get("training_data", {}))

            c1, c2 = st.columns(2)
            c1.markdown("##### ➤ Model Params")
            c1.json(metadata.get("model_params", {}))

            c2.markdown("##### ➤ Vectorizer Params")
            c2.json(metadata.get("vectorizer_params", {}))
