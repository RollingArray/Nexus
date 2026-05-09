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


# ============================================================
# MAIN SCREEN
# ============================================================

def render_prediction_screen():

    st.title(
        "🤖 Model Prediction Studio"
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
            f"Unable to load active model: {e}"
        )

        return

    # ========================================================
    # RUNTIME INFO
    # ========================================================

    render_prediction_runtime(
        model_id=artifacts["model_id"],
        threshold=artifacts["threshold"]
    )

    # ========================================================
    # DATASET UPLOAD
    # ========================================================

    upload_config = (
        render_prediction_upload()
    )

    if not upload_config:

        return

    df = upload_config["df"]

    base_filename = (
        upload_config["base_filename"]
    )
        
    text_columns = (
        upload_config["text_columns"]
    )

    # ========================================================
    # CONTROLS
    # ========================================================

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

    if not prediction_state:

        return

    results_df = prediction_state["results"]

    summary = prediction_state["summary"]

    # ========================================================
    # SUMMARY
    # ========================================================

    render_prediction_summary(
        summary
    )

    # ========================================================
    # ROI SIMULATION
    # ========================================================

    render_prediction_roi(
        summary
    )

    # ========================================================
    # VISUALS
    # ========================================================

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

    # ========================================================
    # RESULTS TABLE
    # ========================================================

    render_prediction_results_table(
        df=results_df,
        selected_columns=text_columns,
        base_filename=base_filename
    )