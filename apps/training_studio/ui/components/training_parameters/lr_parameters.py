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

def render_lr_parameters(
    initial_values=None
):

    # ============================================================
    # INITIAL VALUES
    # ============================================================

    initial_values = (
        initial_values or {}
    )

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

                value=float(

                    initial_values.get(
                        "C",
                        1.0
                    )
                )
            )

            solver_options = [

                "liblinear",

                "lbfgs"
            ]

            solver = st.selectbox(

                "Solver",

                solver_options,

                index=solver_options.index(

                    initial_values.get(

                        "solver",

                        "liblinear"
                    )
                )
            )

        # ====================================================
        # COLUMN 2
        # ====================================================

        with c2:

            max_iter = st.slider(

                "Max Iterations",

                min_value=100,

                max_value=2000,

                value=int(

                    initial_values.get(

                        "max_iter",

                        1000
                    )
                )
            )

            class_weight_options = [

                "balanced",

                "none"
            ]

            saved_weight = (
                initial_values.get(
                    "class_weight"
                )
            )

            if saved_weight is None:

                saved_weight = "none"

            class_weight = st.selectbox(

                "Class Weight",

                class_weight_options,

                index=class_weight_options.index(
                    saved_weight
                )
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