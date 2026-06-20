"""
Validation Run Repository

Author:
-------
Ranjoy Sen

Purpose:
--------
Persists validation executions
for future comparison and audit.
"""

import os

from shared.config.constants import (
    VALIDATION_RUNS_PATH
)
from shared.config.storage import (
    save_json,
    load_json
)

# ============================================================
# SAVE VALIDATION RUN
# ============================================================

def save_validation_run(
    validation_run
):

    os.makedirs(
        VALIDATION_RUNS_PATH,
        exist_ok=True
    )

    path = os.path.join(

        VALIDATION_RUNS_PATH,

        f"{validation_run['run_id']}.json"
    )

    save_json(
        path,
        validation_run
    )

    return path

# ============================================================
# LOAD VALIDATION RUN
# ============================================================

def load_validation_run(
    run_id
):

    path = os.path.join(

        VALIDATION_RUNS_PATH,

        f"{run_id}.json"
    )

    if not os.path.exists(
        path
    ):

        return None

    return load_json(
        path
    )

# ============================================================
# LOAD VALIDATION RUNS
# ============================================================

def load_validation_runs():

    if not os.path.exists(
        VALIDATION_RUNS_PATH
    ):
        return []

    runs = []

    for file_name in sorted(

        os.listdir(
            VALIDATION_RUNS_PATH
        ),

        reverse=True
    ):

        if not file_name.endswith(
            ".json"
        ):
            continue

        runs.append(

            load_json(

                os.path.join(
                    VALIDATION_RUNS_PATH,
                    file_name
                )
            )
        )

    runs.sort(

        key=lambda x:

            x.get(
                "timestamp",
                ""
            ),

        reverse=True
    )

    return runs

# ============================================================
# LOAD MODEL VALIDATION RUNS
# ============================================================

def load_model_validation_runs(
    model_id
):

    return [

        run

        for run in
        load_validation_runs()

        if run.get(
            "model_id"
        ) == model_id
    ]

# ============================================================
# LOAD CHILD VALIDATION RUNS
# ============================================================

def load_child_validation_runs(
    parent_run_id
):

    return [

        run

        for run in
        load_validation_runs()

        if run.get(
            "parent_run_id"
        ) == parent_run_id
    ]