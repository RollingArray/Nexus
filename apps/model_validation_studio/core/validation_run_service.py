"""
Validation Run Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Creates and persists validation
run records.
"""

import uuid

from datetime import datetime

from apps.model_validation_studio.core.validation_run_repository import (
    save_validation_run
)

from shared.services.activity_logger import (
    log_activity
)

from shared.domain.models.validation_run_model import (
    ValidationRunModel
)

from shared.domain.enums.validation_run_type_enum import (
    ValidationRunTypeEnum
)
from shared.utils.datetime_utils import utc_timestamp

# ============================================================
# SAVE VALIDATION RUN
# ============================================================

def create_validation_run(

    metadata,

    dataset_files,

    validation_rows,

    target_column,

    threshold,

    accuracy,

    precision,

    recall,

    risk_pct,

    coverage_pct,

    wrong_auto,

    missed_auto,

    run_type=
        ValidationRunTypeEnum.VALIDATION,

    parent_run_id=None
):
    # ========================================================
    # BUILD VALIDATION RUN OBJECT
    # ========================================================
    validation_run = ValidationRunModel(
        run_id=
            str(
                uuid.uuid4()
            ),

        run_type=
            run_type,

        parent_run_id=
            parent_run_id,

        timestamp=
            utc_timestamp(), 

        model_id=
            metadata["model_id"],

        model_key=
            metadata["model_key"],

        pipeline=
            metadata["pipeline"],

        dataset_files=
            dataset_files,

        validation_rows=
            validation_rows,

        target_column=
            target_column,

        deployment_threshold=
            round(
                float(threshold),
                2
            ),

        accuracy=
            round(
                float(accuracy),
                4
            ),

        precision=
            round(
                float(precision),
                4
            ),

        recall=
            round(
                float(recall),
                4
            ),

        risk_pct=
            round(
                float(risk_pct),
                2
            ),

        coverage_pct=
            round(
                float(coverage_pct),
                2
            ),

        wrong_auto=
            int(
                wrong_auto
            ),

        missed_auto=
            int(
                missed_auto
            )
    )

    run = (
        validation_run
        .to_dict()
    )
    
    # ========================================================
    # SAVE VALIDATION RUN
    # ========================================================
    save_validation_run(
        run
    )

    # ========================================================
    # ACTIVITY LOG
    # ========================================================
    log_activity(

        event_type=
            "model_validated",

        entity_type=
            "model",

        entity_id=
            metadata[
                "model_id"
            ],
        
        message=
            (
                f"Validated "
                f"{metadata['model_id']}"
            ),

        metadata={

            "run_id":
                run["run_id"],

            "run_type":
                run["run_type"],

            "parent_run_id":
                run["parent_run_id"],

            "pipeline":
                metadata[
                    "pipeline"
                ],

            "model_key":
                metadata[
                    "model_key"
                ],
            
            "dataset_files":
                dataset_files,

            "validation_rows":
                validation_rows,

            "target_column":
                target_column,
            
            
        }
    )

    # ========================================================
    # RETURN VALIDATION RUN OBJECT
    # ========================================================
    return run