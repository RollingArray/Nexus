import streamlit as st
from apps.training_studio.ui.components.section_title import section_title

def render_metrics(results):

    section_title(
        "Model Performance",
        "Overall evaluation metrics of the model."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Accuracy", f"{results['accuracy']*100:.1f}%")
    c2.metric("Precision", f"{results['precision']*100:.1f}%")
    c3.metric("Recall", f"{results['recall']*100:.1f}%")

    st.divider()