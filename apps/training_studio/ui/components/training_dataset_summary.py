import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# TRAINING DATASET SUMMARY
# ============================================================

def render_training_dataset_summary(

    dataset_config
):

    if not dataset_config:

        return

    with st.container(border=True):
        # ========================================================
        # SECTION
        # ========================================================

        render_section_title(

            "⚙️ Training Dataset Summary",

            """
            Review the composition of the selected
            training datasets before generating a
            classification model.
            """
        )

        # ========================================================
        # COUNTS
        # ========================================================

        tech_count = (
            dataset_config["tech_count"]
        )

        nontech_count = (
            dataset_config["nontech_count"]
        )

        total_count = (
            tech_count
            + nontech_count
        )

        # ========================================================
        # METRICS
        # ========================================================

        c1, c2, c3 = st.columns(3)

        c1.metric(

            "Tech Records",

            tech_count
        )

        c2.metric(

            "Non-Tech Records",

            nontech_count
        )

        c3.metric(

            "Total Records",

            total_count
        )

        # ========================================================
        # DATASET DETAILS
        # ========================================================

        c1, c2 = st.columns(2)

        with c1:

            st.info(
                f"""
                Selected Tech Dataset

                {dataset_config['selected_tech']['display_name']}
                """,
                icon=MATERIAL_ICONS["info"]
            )

        with c2:

            st.info(
                f"""
                Selected Non-Tech Dataset

                {dataset_config['selected_nontech']['display_name']}
                """,
                icon=MATERIAL_ICONS["info"]
            )