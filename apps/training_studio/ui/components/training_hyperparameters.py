import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# TRAINING HYPERPARAMETERS
# ============================================================

def render_training_hyperparameters():

    # ========================================================
    # SECTION
    # ========================================================
    with st.container(border=True):
        render_section_title(

            "⚙️ Model Configuration",

            """
            Configure training and vectorization
            parameters that control model behavior,
            learning characteristics, and feature
            extraction.
            """
        )

        # ========================================================
        # ALGORITHM
        # ========================================================

        algorithm = st.selectbox(

            "Algorithm",

            [
                "Logistic Regression"
            ]
        )

    # ========================================================
    # MODEL PARAMETERS
    # ========================================================

    with st.container(border=True):
        render_section_title(

            "➜ Training Parameters",

            """
            Configure optimization and class
            balancing behavior.
            """
        )

        c1, c2 = st.columns(2)

        with c1:

            C = st.slider(

                "Regularization Strength (C)",

                min_value=0.01,

                max_value=10.0,

                value=1.0,

                help="""
                Lower values create simpler models.
                Higher values allow more complexity.
                """
            )

            solver = st.selectbox(

                "Solver",

                [
                    "liblinear",
                    "lbfgs"
                ],

                help="""
                Optimization strategy used during
                training.
                """
            )

        with c2:

            max_iter = st.slider(

                "Max Iterations",

                min_value=100,

                max_value=2000,

                value=1000,

                help="""
                Maximum optimization iterations.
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

    # ========================================================
    # VECTORIZATION
    # ========================================================

    with st.container(border=True):
        render_section_title(

            "➜ Text Vectorization",

            """
            Configure how textual metadata is
            transformed into machine learning
            features.
            """
        )

        c1, c2 = st.columns(2)

        with c1:

            max_features = st.slider(

                "Max Features",

                min_value=1000,

                max_value=10000,

                value=3000
            )

            min_df = st.slider(

                "Min Document Frequency",

                min_value=1,

                max_value=10,

                value=2
            )

        with c2:

            ngram = st.selectbox(

                "N-Gram Range",

                [
                    "(1,1)",
                    "(1,2)",
                    "(1,3)"
                ]
            )

            use_stopwords = st.checkbox(

                "Remove Stop Words",

                value=True
            )

        # ========================================================
        # RETURN
        # ========================================================

        return {

            "algorithm":
                algorithm,

            "C":
                C,

            "max_iter":
                max_iter,

            "solver":
                solver,

            "class_weight":
                class_weight,

            "max_features":
                max_features,

            "min_df":
                min_df,

            "ngram":
                ngram,

            "use_stopwords":
                use_stopwords
        }