"""
Embedding Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays embedding configuration
for embedding-based pipelines.
"""

import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# EMBEDDING PARAMETERS
# ============================================================

def render_embedding_parameters():

    with st.container(border=True):

        render_section_title(

            "➜ Embedding Configuration",

            """
            Semantic embeddings are generated
            using a pretrained transformer
            model instead of TF-IDF
            vectorization.
            """
        )

        st.info(
            """
            Embedding Model: all-MiniLM-L6-v2

            Embedding Dimensions: 384

            Runtime: CPU

            Feature Extraction:
            Sentence Transformers
            """,
            icon=MATERIAL_ICONS["info"]
        )

    return {

        "embedding_model":
            "all-MiniLM-L6-v2",

        "embedding_dimensions":
            384
    }