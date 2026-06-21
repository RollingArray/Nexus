import pandas as pd
import streamlit as st

from apps.dataset_studio.core.dataset_manager import (
    get_datasets
)

from shared.config.constants import (
    LABELS,
    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)


# ============================================================
# TRAINING DATASET SELECTOR
# ============================================================

def render_training_dataset_selector():

    with st.container(border=True):
        # ========================================================
        # SECTION
        # ========================================================

        render_section_title(

            "⚙️ Training Dataset Selection",

            """
            Select approved Tech and Non-Tech datasets
            to create the training corpus used for
            model development.
            """
        )

        # ========================================================
        # LOAD DATASETS
        # ========================================================

        datasets = get_datasets()

        if not datasets:

            st.warning(
                "No datasets available.",
                icon=MATERIAL_ICONS["warning"]
            )

            return None

        df_meta = pd.DataFrame(
            datasets
        )

        # ========================================================
        # STATUS
        # ========================================================

        if "status" not in df_meta.columns:

            df_meta["status"] = "active"

        df_active = df_meta[
            df_meta["status"] == "active"
        ].reset_index(drop=True)

        if df_active.empty:

            st.warning(
                "No active datasets available.",
                icon=MATERIAL_ICONS["warning"]
            )

            return None

        # ========================================================
        # SPLIT DATASETS
        # ========================================================

        tech_datasets = df_active[
            df_active["type"] == "tech"
        ]

        nontech_datasets = df_active[
            df_active["type"] == "nontech"
        ]

        if tech_datasets.empty:

            st.error(
                "No Tech datasets available.",
                icon=MATERIAL_ICONS["error"]
            )

            return None

        if nontech_datasets.empty:

            st.error(
                "No Non-Tech datasets available.",
                icon=MATERIAL_ICONS["error"]
            )

            return None

        # ========================================================
        # SELECTION
        # ========================================================

        tech_idx = st.selectbox(

            "Tech Dataset",

            options=tech_datasets.index,

            format_func=lambda i:
                tech_datasets.loc[i][
                    "display_name"
                ]
        )

        nontech_idx = st.selectbox(

            "Non-Tech Dataset",

            options=nontech_datasets.index,

            format_func=lambda i:
                nontech_datasets.loc[i][
                    "display_name"
                ]
        )

        selected_tech = (
            tech_datasets.loc[tech_idx]
        )

        selected_nontech = (
            nontech_datasets.loc[
                nontech_idx
            ]
        )

        # ========================================================
        # LOAD DATA
        # ========================================================

        df_tech = pd.read_excel(
            selected_tech["file_path"]
        )

        df_nontech = pd.read_excel(
            selected_nontech["file_path"]
        )

        # ========================================================
        # LABELS
        # ========================================================

        df_tech["Tag"] = (
            LABELS["NEG"]
        )

        df_nontech["Tag"] = (
            LABELS["POS"]
        )

        # ========================================================
        # COMBINED DATASET
        # ========================================================

        df_combined = pd.concat(

            [
                df_tech,
                df_nontech
            ],

            ignore_index=True
        )

        # ========================================================
        # RETURN
        # ========================================================

        return {

            "selected_tech":
                selected_tech,

            "selected_nontech":
                selected_nontech,

            "df_tech":
                df_tech,

            "df_nontech":
                df_nontech,

            "df_combined":
                df_combined,

            "tech_count":
                len(df_tech),

            "nontech_count":
                len(df_nontech)
        }