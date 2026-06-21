import streamlit as st

from apps.training_studio.core.training_engine import (
    train_model
)

from apps.training_studio.core.training_state import (
    set_training_results
)

from apps.training_studio.ui.components.training_dataset_selector import (
    render_training_dataset_selector
)

from apps.training_studio.ui.components.training_dataset_summary import (
    render_training_dataset_summary
)

from apps.training_studio.ui.components.training_hyperparameters import (
    render_training_hyperparameters
)

from apps.training_studio.ui.components.training_controls import (
    render_training_controls
)

from apps.training_studio.ui.components.training_results import (
    render_training_results
)

from shared.ui.components.page_footer import render_page_footer
from shared.ui.components.page_header import (
    render_page_header
)

from shared.config.constants import (
    ICONS,
    MATERIAL_ICONS
)

from apps.training_studio.ui.components.training_model_initializer import (
    render_training_model_initializer
)

from apps.training_studio.ui.components.training_model_summary import (
    render_training_model_summary
)

# ============================================================
# MAIN SCREEN
# ============================================================

def render_training_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Model Training Studio",

        description="""
        Train enterprise classification models using
        curated datasets and configurable machine
        learning parameters.
        """,

        icon_name=ICONS["training_studio"]
    )

    # ========================================================
    # WORKSPACE
    # ========================================================

    left_panel, right_panel = st.columns(
        [1, 2]
    )

    # ========================================================
    # LEFT PANEL
    # ========================================================

    with left_panel:

        # ----------------------------------------------------
        # MODEL INITIALIZATION
        # ----------------------------------------------------

        initial_config = (
            render_training_model_initializer()
        )

        render_training_model_summary(
            initial_config
        )

        # ----------------------------------------------------
        # DATASET SELECTION
        # ----------------------------------------------------

        dataset_config = (
            render_training_dataset_selector()
        )

        if not dataset_config:

            return

        # ----------------------------------------------------
        # DATASET SUMMARY
        # ----------------------------------------------------

        render_training_dataset_summary(
            dataset_config
        )

        # ========================================================
        # XGBOOST AUTO CLASS WEIGHT
        # ========================================================

        tech_count = int(
            dataset_config[
                "selected_tech"
            ]["rows"]
        )

        nontech_count = int(
            dataset_config[
                "selected_nontech"
            ]["rows"]
        )

        scale_pos_weight = (

            nontech_count
            /
            tech_count

            if tech_count > 0

            else 1.0
        )
        # ========================================================
        # TRAINING CONFIGURATION
        # ========================================================
        
        training_config = (
            render_training_hyperparameters(

                scale_pos_weight=
                    scale_pos_weight,

                initial_config=
                    initial_config
            )
        )

        # ========================================================
        # TRAIN CONTROLS
        # ========================================================
        
        train_clicked = (
            render_training_controls()
        )

        # ========================================================
        # MODEL TRAINING STATUS PLACEHOLDER
        # ========================================================
        
        status_placeholder = st.empty()

        

    # ========================================================
    # TRAIN MODEL
    # ========================================================

    if train_clicked:

        df_combined = (
            dataset_config["df_combined"]
        )

        if df_combined["Tag"].nunique() < 2:

            st.error(
                "Training requires both classes.",
                icon=MATERIAL_ICONS["error"]
            )

            return

        with status_placeholder.container():
            with st.status(
                "Training Model",
                expanded=True
            ) as status:

                ngram_map = {

                    "(1,1)": (1, 1),

                    "(1,2)": (1, 2),

                    "(1,3)": (1, 3)
                }

                # ========================================================
                # BUILD TRAINING PARAMETERS
                # ========================================================

                params = dict(
                    training_config
                )

                # ========================================================
                # NORMALIZE FEATURE PARAMETERS
                # ========================================================

                if training_config.get(
                    "feature_type"
                ) == "tfidf":

                    params["ngram_range"] = (

                        ngram_map[
                            params["ngram"]
                        ]
                    )

                # ========================================================
                # NORMALIZE CLASS WEIGHT
                # ========================================================

                if "class_weight" in params:

                    params["class_weight"] = (

                        None

                        if params["class_weight"]
                        == "none"

                        else "balanced"
                    )

                # ========================================================
                # REMOVE UI-ONLY FIELDS
                # ========================================================

                params.pop(
                    "model_key",
                    None
                )

                params.pop(
                    "ngram",
                    None
                )

                # ========================================================
                # TRAIN
                # ========================================================

                status.write(
                    "Preparing training configuration"
                )
                results = train_model(
                    df=df_combined,

                    model_key=training_config[
                        "model_key"
                    ],

                    params=params,

                    dataset_info={

                        "tech_dataset_id":
                            dataset_config[
                                "selected_tech"
                            ][
                                "dataset_id"
                            ],

                        "tech_dataset":
                            dataset_config[
                                "selected_tech"
                            ][
                                "display_name"
                            ],

                        "nontech_dataset_id":
                            dataset_config[
                                "selected_nontech"
                            ][
                                "dataset_id"
                            ],

                        "nontech_dataset":
                            dataset_config[
                                "selected_nontech"
                            ][
                                "display_name"
                            ],
                        "parent_model_id":
                            (
                                initial_config[
                                    "source_model_id"
                                ]

                                if initial_config

                                else None
                            )
                    },

                    status=status
                )

                set_training_results(
                    results
                )

                status.update(

                    label="Training Complete",

                    state="complete"
                )
                st.rerun()

    # ========================================================
    # RIGHT PANEL
    # ========================================================

    with right_panel:

        render_training_results()
    
    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()