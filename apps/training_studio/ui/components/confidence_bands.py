import streamlit as st
import plotly.graph_objects as go
from apps.training_studio.ui.components.section_title import section_title

def render_confidence_bands(bands):

    section_title(
        "Confidence Bands",
        "Breakdown of predictions by confidence level. Used to guide automation thresholds."
    )
    
    fig = go.Figure(data=[
        go.Bar(x=list(bands.keys()), y=list(bands.values()))
    ])

    fig.update_layout(
        xaxis_title="Confidence Range",
        yaxis_title="Count",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.divider()