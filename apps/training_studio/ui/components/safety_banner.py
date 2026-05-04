
import streamlit as st
from apps.training_studio.ui.components.confusion_matrix import extract_risk_metrics


def render_safety_banner(model_a, model_b, meta_a, meta_b):

    if not meta_a or not meta_b:
        return
    
    with st.container(border=True):
        cm_a = meta_a["diagnostics"]["confusion_matrix"]
        cm_b = meta_b["diagnostics"]["confusion_matrix"]

        risk_a = extract_risk_metrics(cm_a)
        risk_b = extract_risk_metrics(cm_b)

        st.markdown("#### 🛡️ Model Safety Comparison Based on Wrong Auto")
        st.caption(
            "Lower Wrong Auto means safer automation. These are cases where technical data is incorrectly auto-classified as non-technical."
        )
        col1, _, col3 = st.columns([2,1,2])

        col1.metric(model_a, risk_a["wrong_auto"], f"{risk_a['risk_pct']:.2f}%")
        col3.metric(model_b, risk_b["wrong_auto"], f"{risk_b['risk_pct']:.2f}%")

        # -------------------------
        # Winner logic
        # -------------------------
        if risk_a["wrong_auto"] < risk_b["wrong_auto"]:
            winner = model_a
            msg = f"✅ **{model_a} is SAFER** (lower Wrong Auto)"
            st.success(msg)

        elif risk_b["wrong_auto"] < risk_a["wrong_auto"]:
            winner = model_b
            msg = f"✅ **{model_b} is SAFER** (lower Wrong Auto)"
            st.success(msg)

        else:
            st.info("Both models have equal risk")
        
        st.caption(
            f"Tradeoff → Missed Auto: {model_a}: {risk_a['missed_auto']} | {model_b}: {risk_b['missed_auto']}"
        )
    