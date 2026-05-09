import streamlit as st

from apps.model_prediction_studio.core.prediction_service import (
    execute_prediction_pipeline,
    load_active_model_artifacts
)

from apps.model_prediction_studio.core.prediction_state import (
    save_prediction_results,
    get_prediction_results,
    clear_prediction_state
)

from apps.model_prediction_studio.ui.components.prediction_upload import (
    render_prediction_upload
)

from apps.model_prediction_studio.ui.components.prediction_summary import (
    render_prediction_summary
)

from apps.model_prediction_studio.ui.components.prediction_results_table import (
    render_prediction_results_table
)

from shared.ui.components.section_title import (
    section_title
)

from shared.ui.components.confidence_distribution import (
    render_confidence_distribution
)

from shared.ui.components.threshold_impact import (
    render_threshold_impact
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

    metadata = artifacts["metadata"]

    threshold = artifacts["threshold"]

    model_id = artifacts["model_id"]

    # ========================================================
    # ACTIVE MODEL INFO
    # ========================================================

    with st.container(border=True):

        section_title(
            "🟢 Active Deployment",
            "Current production AI configuration."
        )

        c1, c2 = st.columns(2)

        c1.success(
            f"""
            Active Model

            {model_id}
            """
        )

        c2.info(
            f"""
            Deployment Threshold

            {threshold:.2f}
            """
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

    text_columns = (
        upload_config["text_columns"]
    )

    # ========================================================
    # EXECUTION CONTROLS
    # ========================================================

    with st.container(border=True):

        section_title(
            "🚀 Execute Prediction",
            "Run runtime AI classification using deployed configuration."
        )

        c1, c2 = st.columns(2)

        run_prediction = c1.button(
            "Run Prediction",
            key="run_prediction_btn"
        )

        clear_results = c2.button(
            "Clear Results",
            key="clear_prediction_btn"
        )

        # ====================================================
        # CLEAR STATE
        # ====================================================

        if clear_results:

            clear_prediction_state()

            st.success(
                "Prediction state cleared"
            )

            st.rerun()

        # ====================================================
        # RUN INFERENCE
        # ====================================================

        if run_prediction:

            if not text_columns:

                st.error(
                    "Select at least one text column"
                )

                return

            with st.spinner(
                "Running predictions..."
            ):

                import time

                start_time = time.time()

                prediction_results = (
                    execute_prediction_pipeline(
                        df=df,
                        text_columns=text_columns
                    )
                )

                runtime_seconds = round(
                    time.time() - start_time,
                    2
                )

                prediction_results["summary"][
                    "runtime_seconds"
                ] = runtime_seconds

            save_prediction_results(
                prediction_results
            )

            st.success(
                "Prediction completed"
            )

    # ========================================================
    # LOAD STATE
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
        selected_columns=text_columns
    )