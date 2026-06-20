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

from dataclasses import dataclass


@dataclass

class ValidationRun:

    run_id: str

    timestamp: str

    model_id: str

    model_key: str

    pipeline: str

    dataset_name: str

    dataset_rows: int

    target_column: str

    threshold: float

    accuracy: float

    precision: float

    recall: float

    risk_pct: float

    coverage_pct: float

    wrong_auto: int

    missed_auto: int