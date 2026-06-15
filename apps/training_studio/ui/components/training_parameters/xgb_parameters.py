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
    scale_pos_weight=None,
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

                min_value=100,

                max_value=1000,

                value=int(

                    initial_values.get(

                        "n_estimators",

                        300
                    )
                ),
                help="""
                The number of trees to
                build in the ensemble.
                """

            )

            max_depth = st.slider(

                "Max Tree Depth",

                min_value=2,

                max_value=20,

                value=int(

                    initial_values.get(

                        "max_depth",

                        6
                    )
                ),

                help="""
                The maximum depth of each
                decision tree. Higher values
                allow for more complex
                decision boundaries but may
                lead to overfitting.
                """
            )

        with c2:

            learning_rate = st.slider(

                "Learning Rate",

                min_value=0.01,

                max_value=0.50,

                value=float(

                    initial_values.get(

                        "learning_rate",

                        0.10
                    )
                ),

                help="""
                The step size shrinkage
                used in update to prevent
                overfitting. Lower values
                make the model more robust
                but require more trees.
                """

            )

            subsample = st.slider(

                "Subsample",

                min_value=0.5,

                max_value=1.0,

                value=float(

                    initial_values.get(

                        "subsample",

                        0.8
                    )
                ),
                help="""
                The fraction of training
                samples used to grow each
                tree. Lower values prevent
                overfitting but may lead to
                underfitting.
                """
                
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