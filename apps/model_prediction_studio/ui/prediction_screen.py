import streamlit as st

from apps.model_prediction_studio.core.prediction_service import (
    load_active_model_artifacts
)

from apps.model_prediction_studio.core.prediction_state import (
    get_prediction_results
)

from apps.model_prediction_studio.ui.components.prediction_runtime import (
    render_prediction_runtime
)

from apps.model_prediction_studio.ui.components.prediction_upload import (
    render_prediction_upload
)

from apps.model_prediction_studio.ui.components.prediction_controls import (
    render_prediction_controls
)

from apps.model_prediction_studio.ui.components.prediction_summary import (
    render_prediction_summary
)

from apps.model_prediction_studio.ui.components.prediction_results_table import (
    render_prediction_results_table
)

from shared.ui.components.confidence_distribution import (
    render_confidence_distribution
)

from shared.ui.components.threshold_impact import (
    render_threshold_impact
)

from apps.model_prediction_studio.ui.components.prediction_roi import (
    render_prediction_roi
)

from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.config.constants import (
    ICONS,
    MATERIAL_ICONS
)


# ============================================================
# MAIN SCREEN
# ============================================================

def render_prediction_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Model Prediction Studio",

        description="""
        Run AI-powered runtime predictions using deployed
        enterprise classification models.
        """,

        icon_name=ICONS["model_prediction_studio"]
    )

    # ========================================================
    # LOAD ACTIVE MODEL
    # ========================================================

    try:

        artifacts = (
            load_active_model_artifacts()
        )

    except Exception as e:

        st.error(
            f"Unable to load active model: {e}",
            icon=MATERIAL_ICONS["error"]
        )

        return

    # ========================================================
    # ACTIVE DEPLOYMENT
    # ========================================================

    render_prediction_runtime(

        model_key=artifacts["metadata"]["model_key"],

        model_id=artifacts["metadata"]["model_id"],

        pipeline=artifacts["metadata"]["pipeline"],

        version=artifacts["metadata"]["version"],

        accuracy=artifacts["metadata"]["metrics"]["accuracy"],

        threshold=artifacts["threshold"],

        created_at=artifacts["metadata"]["created_at"]
        
    )

    # ========================================================
    # TWO COLUMN WORKSPACE
    # ========================================================

    left_panel, right_panel = st.columns(
        [1, 2]
    )

    # ========================================================
    # LEFT PANEL
    # ========================================================

    with left_panel:

        # ----------------------------------------------------
        # DATASET UPLOAD
        # ----------------------------------------------------

        upload_config = (
            render_prediction_upload()
        )

        # ----------------------------------------------------
        # DEFAULT VALUES
        # ----------------------------------------------------

        df = None

        base_filename = None

        text_columns = []

        # ----------------------------------------------------
        # IF DATASET AVAILABLE
        # ----------------------------------------------------

        if upload_config:

            df = upload_config["df"]

            base_filename = (
                upload_config["base_filename"]
            )

            text_columns = (
                upload_config["text_columns"]
            )

            # ------------------------------------------------
            # EXECUTE PREDICTION
            # ------------------------------------------------

            render_prediction_controls(

                df=df,

                text_columns=text_columns
            )

    # ========================================================
    # LOAD RESULTS
    # ========================================================

    prediction_state = (
        get_prediction_results()
    )

    results_df = None

    summary = None

    if prediction_state:

        results_df = prediction_state["results"]

        summary = prediction_state["summary"]

    # ========================================================
    # RIGHT PANEL
    # ========================================================

    with right_panel:

        # ----------------------------------------------------
        # EMPTY STATE
        # ----------------------------------------------------

        if not summary:

            render_prediction_summary(
                None
            )

        # ----------------------------------------------------
        # RESULTS AVAILABLE
        # ----------------------------------------------------

        else:

            # ------------------------------------------------
            # SUMMARY
            # ------------------------------------------------

            render_prediction_summary(
                summary
            )

            # ------------------------------------------------
            # VISUALS
            # ------------------------------------------------

            confidences = (
                results_df["Confidence"]
            )

            render_confidence_distribution(
                confidences
            )

            render_threshold_impact(

                confidences=confidences,

                current_threshold=summary["threshold"]
            )

            # ------------------------------------------------
            # RESULTS TABLE
            # ------------------------------------------------

            render_prediction_results_table(

                df=results_df,

                selected_columns=text_columns,

                base_filename=base_filename
            )

            # ------------------------------------------------
            # ROI
            # ------------------------------------------------

            render_prediction_roi(
                summary
            )

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()
