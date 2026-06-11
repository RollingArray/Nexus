import streamlit as st
import plotly.graph_objects as go
from shared.ui.components.section_title import render_section_title

def render_roc_curve(roc_data):

    with st.container(border=True):
        render_section_title(
            "⚙️ ROC Curve",
            "Measures how well the model separates classes. Higher AUC = better separation."
        )

        fpr, tpr, roc_auc = roc_data

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=fpr, y=tpr,
            mode="lines",
            name=f"AUC = {roc_auc:.2f}"
        ))

        fig.update_layout(
            xaxis_title="False Positive Rate",
            yaxis_title="True Positive Rate",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)
