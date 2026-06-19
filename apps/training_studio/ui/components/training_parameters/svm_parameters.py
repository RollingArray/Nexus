"""
Linear SVM Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Collect training parameters for
Linear Support Vector Machine models.

Notes:
------
Linear SVM performs exceptionally well
for sparse TF-IDF text classification
problems and typically requires only a
small number of tunable parameters.
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# SVM PARAMETERS
# ============================================================

def render_svm_parameters(
    initial_values=None
):

    with st.container(border=True):

        render_section_title(

            "➜ Linear SVM Parameters",

            """
            Configure regularization,
            class balancing, and
            decision boundary behavior
            for the Linear Support
            Vector Machine classifier.
            """
        )
        # ============================================================
        # INITIAL VALUES
        # ============================================================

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
            maximizing the decision margin
            and minimizing classification
            errors.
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
                max_iter,
        }