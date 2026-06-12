"""
Logistic Regression Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Captures Logistic Regression
training hyperparameters.

Used By:
--------
- TF-IDF + Logistic Regression
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# LOGISTIC REGRESSION PARAMETERS
# ============================================================

def render_lr_parameters():

    with st.container(border=True):

        render_section_title(

            "➜ Logistic Regression Parameters",

            """
            Configure optimization,
            regularization, and class
            balancing behavior for the
            Logistic Regression model.
            """
        )

        c1, c2 = st.columns(2)

        # ====================================================
        # COLUMN 1
        # ====================================================

        with c1:

            C = st.slider(

                "Regularization Strength (C)",

                min_value=0.01,

                max_value=10.0,

                value=1.0,

                help="""
                Lower values create simpler
                models with stronger
                regularization.
                """
            )

            solver = st.selectbox(

                "Solver",

                [
                    "liblinear",
                    "lbfgs"
                ],

                help="""
                Optimization strategy used
                during model training.
                """
            )

        # ====================================================
        # COLUMN 2
        # ====================================================

        with c2:

            max_iter = st.slider(

                "Max Iterations",

                min_value=100,

                max_value=2000,

                value=1000,

                help="""
                Maximum optimization
                iterations allowed.
                """
            )

            class_weight = st.selectbox(

                "Class Weight",

                [
                    "balanced",
                    "none"
                ],

                help="""
                Compensates for class
                imbalance during training.
                """
            )

        # ====================================================
        # RETURN
        # ====================================================

        return {

            "C":
                C,

            "solver":
                solver,

            "max_iter":
                max_iter,

            "class_weight":
                class_weight
        }