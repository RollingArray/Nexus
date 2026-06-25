from enum import Enum


class StudioTypeEnum(
    Enum
):

    DATASET_STUDIO = (
        "Dataset Studio"
    )

    TRAINING_STUDIO = (
        "Training Studio"
    )

    MODEL_REGISTRY_STUDIO = (
        "Model Registry Studio"
    )

    VALIDATION_STUDIO = (
        "Validation Studio"
    )

    PREDICTION_STUDIO = (
        "Prediction Studio"
    )