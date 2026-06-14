"""
XGBoost Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Captures XGBoost training
hyperparameters used by the
TF-IDF + XGBoost pipeline.
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# XGBOOST PARAMETERS
# ============================================================

def render_xgb_parameters(
    scale_pos_weight=None
):

    with st.container(border=True):

        render_section_title(

            "➜ XGBoost Parameters",

            """
            Configure gradient boosting
            behavior, learning rate,
            and tree complexity.
            """
        )

        c1, c2 = st.columns(2)

        with c1:

            n_estimators = st.slider(

                "Number of Trees",

                min_value=50,

                max_value=1000,

                value=300,

                step=50
            )

            max_depth = st.slider(

                "Max Tree Depth",

                min_value=3,

                max_value=12,

                value=6
            )

        with c2:

            learning_rate = st.slider(

                "Learning Rate",

                min_value=0.01,

                max_value=0.5,

                value=0.1
            )

            subsample = st.slider(

                "Subsample",

                min_value=0.5,

                max_value=1.0,

                value=0.8
            )

            # ====================================================
            # AUTO CLASS WEIGHT
            # ====================================================

            if scale_pos_weight is not None:

                st.metric(

                    "Auto Class Weight",

                    f"{scale_pos_weight:.2f}"
                )

                st.caption(
                    """
                    Automatically calculated
                    from the selected training
                    datasets to compensate for
                    class imbalance.
                    """
                )

        return {

            "n_estimators":
                n_estimators,

            "max_depth":
                max_depth,

            "learning_rate":
                learning_rate,

            "subsample":
                subsample,
        }