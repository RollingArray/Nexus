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
    min_confidence,
    search_column,
    search_value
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

    # ========================================================
    # SEARCH FILTER
    # ========================================================

    if search_column and search_value:

        filtered_df = filtered_df[
            filtered_df[search_column]
            .astype(str)
            .str.contains(
                search_value,
                case=False,
                na=False
            )
        ]

    return filtered_df


# ============================================================
# COLOR ACTIONS
# ============================================================

def style_action_column(val):

    if val == "Auto Process":

        return (
            "color: #00c853; "
            "font-weight: bold;"
        )

    return (
        "color: #ff5252; "
        "font-weight: bold;"
    )


# ============================================================
# COLOR CONFIDENCE
# ============================================================

def style_confidence(val):

    if val >= 90:

        return (
            "color: #00c853; "
            "font-weight: bold;"
        )

    elif val >= 70:

        return (
            "color: #ffd600; "
            "font-weight: bold;"
        )

    return (
        "color: #ff5252; "
        "font-weight: bold;"
    )


# ============================================================
# RESULTS TABLE
# ============================================================

def render_prediction_results_table(
    df,
    selected_columns
):

    with st.container(border=True):

        render_section_title(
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
                "Minimum Confidence (%)",
                min_value=0,
                max_value=100,
                value=0,
                step=1,
                key="prediction_conf_filter"
            )

        # ====================================================
        # SEARCH
        # ====================================================

        st.markdown(
            "### 🔍 Search Records"
        )

        s1, s2 = st.columns(2)

        with s1:

            search_column = st.selectbox(
                "Search Column",
                options=selected_columns,
                key="prediction_search_column"
            )

        with s2:

            search_value = st.text_input(
                "Search Value",
                key="prediction_search_value"
            )

        # ====================================================
        # FORMAT CONFIDENCE
        # ====================================================

        df_display = df.copy()

        df_display["Confidence"] = (
            df_display["Confidence"] * 100
        ).round(1)

        # ====================================================
        # FILTER
        # ====================================================

        filtered_df = apply_prediction_filters(
            df=df_display,
            action_filter=action_filter,
            min_confidence=min_confidence,
            search_column=search_column,
            search_value=search_value
        )

        # ====================================================
        # DISPLAY COLUMNS
        # ====================================================

        display_columns = (
            selected_columns
            + [
                "Prediction",
                "Confidence",
                "Action"
            ]
        )

        filtered_df = filtered_df[
            display_columns
        ]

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
        # SORT
        # ====================================================

        filtered_df = filtered_df.sort_values(
            by="Confidence",
            ascending=False
        )

        # ====================================================
        # STYLING
        # ====================================================

        styled_df = (
            filtered_df.style
            .map(
                style_action_column,
                subset=["Action"]
            )
            .map(
                style_confidence,
                subset=["Confidence"]
            )
            .format({
                "Confidence":
                    "{:.1f}%"
            })
        )

        # ====================================================
        # DISPLAY TABLE
        # ====================================================

        st.dataframe(
            styled_df,
            use_container_width=True,
            height=550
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
                    "Records predicted as technical fields requiring manual review."
                )

                st.dataframe(
                    review_df,
                    use_container_width=True,
                    height=300
                )