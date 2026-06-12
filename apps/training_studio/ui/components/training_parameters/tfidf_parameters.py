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

def render_tfidf_parameters():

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

                value=3000,

                help="""
                Maximum vocabulary size used
                during vectorization.
                """
            )

            min_df = st.slider(

                "Min Document Frequency",

                min_value=1,

                max_value=10,

                value=2,

                help="""
                Ignore terms appearing in
                fewer than the specified
                number of documents.
                """
            )

        # ====================================================
        # COLUMN 2
        # ====================================================

        with c2:

            ngram = st.selectbox(

                "N-Gram Range",

                [
                    "(1,1)",
                    "(1,2)",
                    "(1,3)"
                ],

                help="""
                Controls whether individual
                words or word combinations
                are used as features.
                """
            )

            use_stopwords = st.checkbox(

                "Remove Stop Words",

                value=True,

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