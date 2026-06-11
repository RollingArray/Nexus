import streamlit as st
import plotly.graph_objects as go
import numpy as np
from shared.config.constants import LABEL_ORDER
from shared.ui.components.section_title import render_section_title

# ============================
# CONFUSION MATRIX

def render_confusion_matrix(cm):
    with st.container(border=True):
        render_section_title(
            "⚙️ Confusion Matrix",
            "Shows how predictions compare with actual labels. Focus on minimizing **Wrong Auto (risk)** while maintaining automation."
        )

        cm = np.array(cm)
        total = cm.sum()
        percent = (cm / total) * 100

        cell_text = [
            [
                f"{cm[0][0]}<br>({percent[0][0]:.1f}%)<br>Safe Auto",
                f"{cm[0][1]}<br>({percent[0][1]:.1f}%)<br>Missed Auto",
            ],
            [
                f"{cm[1][0]}<br>({percent[1][0]:.1f}%)<br>Wrong Auto",
                f"{cm[1][1]}<br>({percent[1][1]:.1f}%)<br>Correct Review",
            ]
        ]

        color_map = np.array([[1, 2], [3, 1]])

        colorscale = [
            [0.0, "#06a004"],
            [0.33, "#06a004"],
            [0.34, "#be9902"],
            [0.66, "#be9902"],
            [0.67, "#ce1905"],
            [1.0, "#ce1905"]
        ]

        fig = go.Figure(data=go.Heatmap(
            z=color_map,
            x=LABEL_ORDER,
            y=LABEL_ORDER,
            text=cell_text,
            texttemplate="%{text}",
            textfont={"size": 14, "color": "white"},
            colorscale=colorscale,
            showscale=False
        ))

        fig.update_layout(
            xaxis_title="Predicted →",
            yaxis_title="Actual ↓",
            template="plotly_dark",
            height=400
        )

        fig.update_yaxes(autorange="reversed")

        st.plotly_chart(fig, use_container_width=True)

# ============================
# RISK METRICS
# ============================
def extract_risk_metrics(cm):
    cm = list(cm)

    correct_auto = cm[0][0]
    missed_auto = cm[0][1]
    wrong_auto = cm[1][0]   # 🔥 MOST IMPORTANT
    correct_review = cm[1][1]

    total = sum(sum(row) for row in cm)

    return {
        "wrong_auto": wrong_auto,
        "missed_auto": missed_auto,
        "correct_auto": correct_auto,
        "correct_review": correct_review,
        "risk_pct": (wrong_auto / total) * 100 if total else 0
    }
