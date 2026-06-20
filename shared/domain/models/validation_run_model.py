"""
Validation Run Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents a persisted validation
execution performed against a model.
"""

from dataclasses import (
    dataclass,
    asdict
)

from typing import (
    Optional
)

from shared.domain.enums.validation_run_type_enum import (
    ValidationRunTypeEnum
)

@dataclass

class ValidationRunModel:

    # Required

    run_id: str

    run_type: ValidationRunTypeEnum

    timestamp: str

    model_id: str# Required

    model_key: str

    pipeline: str

    dataset_files: list[str]

    validation_rows: int

    target_column: str

    deployment_threshold: float

    accuracy: float

    precision: float

    recall: float

    risk_pct: float

    coverage_pct: float

    wrong_auto: int

    missed_auto: int

    # Optional
    
    parent_run_id: Optional[str] = None

    # ========================================================
    # SERIALIZATION
    # ========================================================

    def to_dict(self):

        data = asdict(
            self
        )

        data["run_type"] = (
            self.run_type.value
        )

        return data