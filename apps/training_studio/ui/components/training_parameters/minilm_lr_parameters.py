"""
MiniLM + Logistic Regression Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Collect training parameters for
MiniLM embedding models using
Logistic Regression classification.

Notes:
------
MiniLM generates semantic embeddings
while Logistic Regression performs
classification on top of those embeddings.
"""

import streamlit as st

from shared.ui.components.section_title import render_section_title


# ============================================================
# MINILM + LR PARAMETERS
# ============================================================

def render_minilm_lr_parameters(
    initial_values=None
):

    with st.container(border=True):

        render_section_title(

            "➜ MiniLM Pipeline Parameters",

            """
            Configure semantic embedding
            generation and classifier
            behavior for the MiniLM-based
            enterprise text classification
            pipeline.
            """
        )
        initial_values = (
            initial_values or {}
        )

        c_value = st.number_input(

            "Regularization (C)",

            min_value=0.01,

            max_value=100.0,

            value=float(

                initial_values.get(
                    "C",
                    1.0
                )
            ),

            step=0.1,

            help="""
            Controls the tradeoff between
            maximizing generalization and
            minimizing classification errors.
            """
        )

        max_iter = st.number_input(

            "Maximum Iterations",

            min_value=100,

            max_value=10000,

            value=int(

                initial_values.get(
                    "max_iter",
                    1000
                )
            ),

            step=100
        )

        return {

            "C":
                c_value,

            "max_iter":
                max_iter
        }