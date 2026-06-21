import streamlit as st
import pandas as pd
from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import render_section_title

def render_feature_importance(features):

    with st.container(border=True):
        render_section_title(
            "⚙️ Top Drivers of Model Decisions",
            "Words that influence classification. Helps understand model behavior."
        )

        colA, colB = st.columns(2)

        with colA:
            st.markdown("###### Drives 'No Tech Data'")
            data = features.get("drives_nontech", [])
            if data:
                st.dataframe(pd.DataFrame(data, columns=["Word", "Impact"]))
            else:
                st.info(
                    "No signals",
                    icon=MATERIAL_ICONS["info"]
                )

        with colB:
            st.markdown("###### Drives 'Tech Data'")
            data = features.get("drives_tech", [])
            if data:
                st.dataframe(pd.DataFrame(data, columns=["Word", "Impact"]))
            else:
                st.info(
                    "No signals",
                    icon=MATERIAL_ICONS["info"]
                )
