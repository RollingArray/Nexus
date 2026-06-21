import streamlit as st
import os

from shared.ui.components.section_title import (
    render_section_title
)

from shared.config.storage import save_json

from shared.services.activity_logger import (
    log_activity
)

from apps.model_validation_studio.core.validation_run_service import (
    create_validation_run
)

from shared.domain.enums.validation_run_type_enum import (
    ValidationRunTypeEnum
)

from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# SAVE UI
# ============================================================

def render_validation_save(
    model_path,
    metadata,
    threshold,
    risk_pct,
    coverage_pct,
    parent_run_id
):

    with st.container(border=True):

        render_section_title(
            "⚙️ Save Decision Threshold",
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
                """,
                icon=MATERIAL_ICONS["info"]
            )

        # ====================================================
        # SAVE BUTTON
        # ====================================================

        if st.button(
            "Save Threshold",
            type="primary",
            use_container_width=True,
            key="save_validation_threshold".capitalize,
            icon=MATERIAL_ICONS["save"]
        ):

            save_threshold_to_metadata(
                model_path=model_path,
                metadata=metadata,
                threshold=threshold,
                risk_pct=risk_pct,
                coverage_pct=coverage_pct
            )

            # ====================================================
            # SAVE THRESHOLD UPDATE RUN
            # ====================================================

            parent_run = (
                st.session_state.get(
                    "current_validation_run"
                )
            )

            if parent_run:

                create_validation_run(

                    run_type=
                        ValidationRunTypeEnum.THRESHOLD_UPDATE,

                    parent_run_id=
                        parent_run_id,

                    metadata=
                        metadata,

                    dataset_files=
                        parent_run[
                            "dataset_files"
                        ],

                    validation_rows=
                        parent_run[
                            "validation_rows"
                        ],

                    target_column=
                        parent_run[
                            "target_column"
                        ],

                    threshold=
                        threshold,

                    accuracy=
                        parent_run[
                            "accuracy"
                        ],

                    precision=
                        parent_run[
                            "precision"
                        ],

                    recall=
                        parent_run[
                            "recall"
                        ],

                    risk_pct=
                        risk_pct,

                    coverage_pct=
                        coverage_pct,

                    wrong_auto=
                        parent_run[
                            "wrong_auto"
                        ],

                    missed_auto=
                        parent_run[
                            "missed_auto"
                        ]
                )

            metadata_path = os.path.join(
                model_path,
                "metadata.json"
            )

            st.success(
                "Deployment threshold saved successfully",
                icon=MATERIAL_ICONS["success"]
            )

            st.caption(
                f"Updated Metadata: {metadata_path}"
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
