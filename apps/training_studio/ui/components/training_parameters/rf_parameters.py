"""
Random Forest Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Captures Random Forest training
hyperparameters used by the
TF-IDF + Random Forest pipeline.
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# RANDOM FOREST PARAMETERS
# ============================================================

def render_rf_parameters(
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

            "➜ Random Forest Parameters",

            """
            Configure tree construction,
            ensemble size, and class
            balancing behavior for the
            Random Forest model.
            """
        )

        c1, c2 = st.columns(2)

        # ====================================================
        # COLUMN 1
        # ====================================================

        with c1:

            n_estimators = st.slider(

                "Number of Trees",

                min_value=100,

                max_value=1000,

                value=int(

                    initial_values.get(

                        "n_estimators",

                        300
                    )
                ),

                help="""
                Number of decision trees
                in the forest. Higher values
                improve stability but increase
                training time.
                """
            )

            max_depth = st.slider(

                "Max Tree Depth",

                min_value=2,

                max_value=30,

                value=int(

                    initial_values.get(

                        "max_depth",

                        10
                    )
                ),

                help="""
                Controls how deep each tree
                can grow. Shallower trees
                reduce overfitting.
                """
            )
                        
        # ====================================================
        # COLUMN 2
        # ====================================================

        with c2:

            min_samples_split = st.slider(

                "Minimum Samples Split",

                min_value=2,

                max_value=20,

                value=int(

                    initial_values.get(

                        "min_samples_split",

                        2
                    )
                ),
                help="""
                Minimum number of samples
                required before a node
                can be split. Higher values
                reduce overfitting.
                """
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
                ),
                help="""
                Adjusts the weight of each
                class to handle imbalanced
                datasets. Use 'balanced'
                to automatically adjust weights
                inversely proportional to class
                frequencies.
                """
            )

        # ====================================================
        # RETURN
        # ====================================================

        return {

            "n_estimators":
                n_estimators,

            "max_depth":
                max_depth,

            "min_samples_split":
                min_samples_split,

            "class_weight":
                class_weight
        }