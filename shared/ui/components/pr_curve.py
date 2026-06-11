import streamlit as st
import plotly.graph_objects as go
from shared.ui.components.section_title import render_section_title

def render_pr_curve(pr_data):

    with st.container(border=True):
        render_section_title(
            "⚙️ Precision-Recall Curve",
            "Focuses on performance for the positive class. Critical when data is imbalanced."
        )

        precision_vals, recall_vals = pr_data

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
