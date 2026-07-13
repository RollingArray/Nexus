"""
Threshold Slider

Author:
-------
Ranjoy Sen

Purpose:
--------
Allows users to configure
deployment confidence
thresholds.
"""

import streamlit as st

from shared.config.constants import MATERIAL_ICONS

from shared.ui.components.section_title import render_section_title

# ============================================================
# THRESHOLD SLIDER
# ============================================================


def render_threshold_slider(default_threshold=0.85):

    with st.container(border=True):

        render_section_title(
            "Decision Threshold",
            "Higher threshold reduces Wrong Auto risk but also reduces automation coverage.",
        )

        threshold = st.slider(
            "Auto Classification Threshold",
            min_value=0.0,
            max_value=0.99,
            value=float(default_threshold),
            step=0.01,
            key="validation_threshold",
        )

        st.info(
            f"""
            Current Threshold: {threshold:.2f}

            • Lower Threshold → More automation, higher risk  
            • Higher Threshold → Safer automation, lower coverage
            """,
            icon=MATERIAL_ICONS["info"],
        )

        return threshold
