import streamlit as st
import time

from shared.ui.components.section_title import (
    render_section_title
)

from apps.model_prediction_studio.core.prediction_service import (
    execute_prediction_pipeline
)

from apps.model_prediction_studio.core.prediction_state import (
    save_prediction_results,
    clear_prediction_state
)

from shared.services.activity_logger import (
    log_activity
)

from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# PREDICTION CONTROLS
# ============================================================

def render_prediction_controls(
    df,
    text_columns
):

    with st.container(border=True):

        render_section_title(
            "⚙️ Execute Prediction",
            "Run runtime AI classification using deployed configuration."
        )

        c1, c2 = st.columns(2)

        run_prediction = c1.button(
            "Run Prediction",
            key="run_prediction_btn",
            icon=MATERIAL_ICONS["prediction"],
            type="primary",
            use_container_width=True,
        )

        clear_results = c2.button(
            "Clear Results",
            key="clear_prediction_btn",
            icon=MATERIAL_ICONS["close"],
            type="secondary",
            use_container_width=True,
        )

        # ====================================================
        # CLEAR
        # ====================================================

        if clear_results:

            clear_prediction_state()

            st.success(
                "Prediction state cleared",
                icon=MATERIAL_ICONS["success"]
            )

            st.rerun()

        # ====================================================
        # EXECUTE
        # ====================================================

        if run_prediction:

            if not text_columns:

                st.error(
                    "Select at least one text column",
                    icon=MATERIAL_ICONS["error"]
                )

                return

            with st.spinner(
                "Running predictions..."
            ):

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
                f"""
                Prediction completed
                in {runtime_seconds} sec
                """,
                icon=MATERIAL_ICONS["success"]
            )

            # =================================================
            # ACTIVITY LOG
            # =================================================

            log_activity(

                event_type=
                    "prediction_executed",

                entity_type=
                    "prediction",

                entity_id=
                    prediction_results[
                        "summary"
                    ].get(
                        "prediction_id",
                        "prediction"
                    ),

                message=
                    (
                        f"Executed predictions "
                        f"using "
                        f"{prediction_results['summary'].get('model_id', 'model')}"
                    ),

                metadata={

                    "model_id":
                        prediction_results[
                            "summary"
                        ].get(
                            "model_id"
                        ),
                        
                    "rows_processed":
                        len(df),

                    "runtime_seconds":
                        runtime_seconds,

                    "text_columns":
                        text_columns,

                    "predicted_nontech":
                        prediction_results[
                            "summary"
                        ].get(
                            "predicted_nontech"
                        ),

                    "predicted_tech":
                        prediction_results[
                            "summary"
                        ].get(
                            "predicted_tech"
                        ),

                    "avg_confidence":
                        prediction_results[
                            "summary"
                        ].get(
                            "avg_confidence"
                        )
                }
            )