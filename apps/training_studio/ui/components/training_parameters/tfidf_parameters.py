"""
TF-IDF Parameters

Author:
-------
Ranjoy Sen

Purpose:
--------
Captures TF-IDF vectorization
configuration used for text
feature extraction.

Used By:
--------
- TF-IDF + Logistic Regression
- TF-IDF + Random Forest
- TF-IDF + XGBoost
"""

import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# TF-IDF PARAMETERS
# ============================================================

def render_tfidf_parameters(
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

            "➜ TF-IDF Vectorization Parameters",

            """
            Configure how textual metadata
            is transformed into numerical
            features for machine learning
            models.
            """
        )

        c1, c2 = st.columns(2)

        # ====================================================
        # COLUMN 1
        # ====================================================

        with c1:

            max_features = st.slider(

                "Max Features",

                min_value=1000,

                max_value=10000,

                value=int(

                    initial_values.get(

                        "max_features",

                        3000
                    )
                )
            )

            min_df = st.slider(

                "Min Document Frequency",

                min_value=1,

                max_value=10,

                value=int(

                    initial_values.get(

                        "min_df",

                        2
                    )
                )
            )

        # ====================================================
        # COLUMN 2
        # ====================================================

        with c2:

            saved_ngram = tuple(

                initial_values.get(

                    "ngram_range",

                    [1, 2]
                )
            )

            ngram_mapping = {

                (1, 1): "(1,1)",

                (1, 2): "(1,2)",

                (1, 3): "(1,3)"
            }

            ngram_options = [

                "(1,1)",

                "(1,2)",

                "(1,3)"
            ]

            ngram = st.selectbox(

                "N-Gram Range",

                ngram_options,

                index=ngram_options.index(

                    ngram_mapping.get(

                        saved_ngram,

                        "(1,2)"
                    )
                ),

                help="""
                Controls whether individual
                words or word combinations
                are used as features.
                """
            )
            
            use_stopwords = st.checkbox(

                "Remove Stop Words",

                value=bool(

                    initial_values.get(

                        "stop_words"
                    )
                ),

                help="""
                Removes common English words
                that typically provide little
                predictive value.
                """
            )

        # ====================================================
        # RETURN
        # ====================================================

        return {

            "max_features":
                max_features,

            "min_df":
                min_df,

            "ngram":
                ngram,

            "use_stopwords":
                use_stopwords
        }