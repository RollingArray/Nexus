import streamlit as st
import plotly.graph_objects as go
from shared.ui.components.section_title import render_section_title

def render_confidence_distribution(probs):
    with st.container(border=True):
        render_section_title(
            "Confidence Distribution",
            "Distribution of prediction confidence. Helps identify uncertainty zones."
        )

        fig = go.Figure()
        fig.add_trace(go.Histogram(x=probs, nbinsx=20))

        fig.update_layout(
            xaxis_title="Confidence",
            yaxis_title="Count",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.divider()
