import streamlit as st
import os

from shared.ui.components.section_title import (
    render_section_title
)

from shared.config.storage import save_json

from shared.services.activity_logger import (
    log_activity
)

# ============================================================
# SAVE DEPLOYMENT THRESHOLD
# ============================================================

def save_threshold_to_metadata(
    model_path,
    metadata,
    threshold,
    risk_pct,
    coverage_pct
):

    metadata["deployment_config"] = {

        "threshold": round(
            float(threshold), 2
        ),

        "risk_pct": round(
            float(risk_pct), 2
        ),

        "coverage_pct": round(
            float(coverage_pct), 2
        )
    }

    metadata_path = os.path.join(
        model_path,
        "metadata.json"
    )

    save_json(
        metadata_path,
        metadata
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================

    log_activity(

        event_type=
            "deployment_threshold_updated",

        entity_type=
            "model",

        entity_id=
            metadata[
                "model_id"
            ],

        message=
            (
                f"Updated deployment threshold "
                f"for {metadata['model_id']}"
            ),

        metadata={

            "threshold":
                round(
                    float(threshold),
                    2
                ),

            "risk_pct":
                round(
                    float(risk_pct),
                    2
                ),

            "coverage_pct":
                round(
                    float(coverage_pct),
                    2
                )
        }
    )


# ============================================================
# SAVE UI
# ============================================================

def render_validation_save(
    model_path,
    metadata,
    threshold,
    risk_pct,
    coverage_pct
):

    with st.container(border=True):

        render_section_title(
            "⚙️ Save Deployment Threshold",
            "Save validated threshold for future production usage."
        )

        current_config = metadata.get(
            "deployment_config",
            {}
        )

        if current_config:

            st.info(
                f"""
                Existing Saved Threshold: 
                {current_config.get('threshold', 'N/A')}
                """
            )

        # ====================================================
        # SAVE BUTTON
        # ====================================================

        if st.button(
            "Save Threshold",
            key="save_validation_threshold"
        ):

            save_threshold_to_metadata(
                model_path=model_path,
                metadata=metadata,
                threshold=threshold,
                risk_pct=risk_pct,
                coverage_pct=coverage_pct
            )

            metadata_path = os.path.join(
                model_path,
                "metadata.json"
            )

            st.success(
                "Deployment threshold saved successfully"
            )

            st.caption(
                f"Updated Metadata: {metadata_path}"
            )
