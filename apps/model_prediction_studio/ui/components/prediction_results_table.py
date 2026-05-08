import streamlit as st
import pandas as pd

from shared.ui.components.section_title import (
    section_title
)


# ============================================================
# FILTER RESULTS
# ============================================================

def apply_prediction_filters(
    df,
    action_filter,
    min_confidence
):

    filtered_df = df.copy()

    # ========================================================
    # ACTION FILTER
    # ========================================================

    if action_filter != "All":

        filtered_df = filtered_df[
            filtered_df["Action"]
            == action_filter
        ]

    # ========================================================
    # CONFIDENCE FILTER
    # ========================================================

    filtered_df = filtered_df[
        filtered_df["Confidence"]
        >= min_confidence
    ]

    return filtered_df


# ============================================================
# RESULTS TABLE
# ============================================================

def render_prediction_results_table(
    df
):

    with st.container(border=True):

        section_title(
            "📋 Prediction Results",
            "Runtime AI classification results."
        )

        # ====================================================
        # FILTERS
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            action_filter = st.selectbox(
                "Filter by Action",
                [
                    "All",
                    "Auto Process",
                    "Needs Review"
                ],
                key="prediction_action_filter"
            )

        with c2:

            min_confidence = st.slider(
                "Minimum Confidence",
                min_value=0.0,
                max_value=1.0,
                value=0.0,
                step=0.01,
                key="prediction_conf_filter"
            )

        # ====================================================
        # APPLY FILTERS
        # ====================================================

        filtered_df = apply_prediction_filters(
            df=df,
            action_filter=action_filter,
            min_confidence=min_confidence
        )

        # ====================================================
        # SUMMARY
        # ====================================================

        st.caption(
            f"""
            Showing {len(filtered_df)}
            of {len(df)} records
            """
        )

        # ====================================================
        # SORTING
        # ====================================================

        filtered_df = filtered_df.sort_values(
            by="Confidence",
            ascending=False
        )

        # ====================================================
        # DISPLAY
        # ====================================================

        st.dataframe(
            filtered_df,
            use_container_width=True,
            height=500
        )

        # ====================================================
        # REVIEW QUEUE
        # ====================================================

        review_df = filtered_df[
            filtered_df["Action"]
            == "Needs Review"
        ]

        if len(review_df) > 0:

            with st.expander(
                "⚠️ Review Queue"
            ):

                st.caption(
                    "Items requiring manual review."
                )

                st.dataframe(
                    review_df,
                    use_container_width=True
                )