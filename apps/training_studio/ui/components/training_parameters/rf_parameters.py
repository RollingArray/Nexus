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

def render_rf_parameters():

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

                min_value=50,

                max_value=1000,

                value=200,

                step=50,

                help="""
                Number of decision trees
                in the forest. Higher values
                improve stability but increase
                training time.
                """
            )

            max_depth_option = st.selectbox(

                "Max Tree Depth",

                [
                    "Unlimited",
                    5,
                    10,
                    20,
                    30,
                    50
                ],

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

                "Min Samples Split",

                min_value=2,

                max_value=20,

                value=2,

                help="""
                Minimum number of samples
                required before a node
                can be split.
                """
            )

            class_weight = st.selectbox(

                "Class Weight",

                [
                    "balanced",
                    "none"
                ],

                help="""
                Apply weighting to compensate
                for class imbalance.
                """
            )

        # ====================================================
        # NORMALIZATION
        # ====================================================

        max_depth = (

            None

            if max_depth_option
            == "Unlimited"

            else max_depth_option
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