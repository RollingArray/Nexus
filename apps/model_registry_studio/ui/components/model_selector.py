import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# MODEL COMPARISON SELECTOR
# ============================================================

def render_model_selector(
    df
):

    # ========================================================
    # EMPTY STATE
    # ========================================================

    if df.empty:

        st.info(
            """
            No registered models available for comparison.
            Train and register models to begin performance
            and safety analysis. 
            """,
            icon=MATERIAL_ICONS["info"]
        )

        return None, None, None

    # ========================================================
    # SECTION
    # ========================================================

    with st.container(border=True):

        render_section_title(

            "Model Comparison Setup",

            """
            Select two registered models to compare
            performance metrics, operational risk,
            and deployment readiness. Use the insights
            from this analysis to inform promotion decisions
            and production assignments across the DataLense platform.
            """
        )

        # ====================================================
        # AVAILABLE MODELS
        # ====================================================

        model_options = (
            df["pipeline"]
            .tolist()
        )

        model_lookup = dict(

            zip(

                df["pipeline"],

                df["model_id"]
            )
        )

        # ====================================================
        # PATH LOOKUP
        # ====================================================

        def get_model_path(
            pipeline
        ):

            model_id = model_lookup[
                pipeline
            ]

            return (
                df[
                    df["model_id"]
                    == model_id
                ]
                .iloc[0]["path"]
            )

        # ====================================================
        # MODEL SELECTION
        # ====================================================

        c1, c2 = st.columns(2)

        with c1:

            if "model_a" not in st.session_state:

                st.session_state.model_a = (
                    model_options[0]
                )

            model_a = st.selectbox(

                label="Primary Model",

                options=model_options,

                key="model_a"
            )

        with c2:

            model_b = st.selectbox(

                label="Comparison Model",

                options=[
                    "-- Select Model --"
                ] + model_options,

                key="model_b"
            )

        return (

            model_a,

            model_b,

            get_model_path
        )