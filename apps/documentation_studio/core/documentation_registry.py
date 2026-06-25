"""
Documentation Registry

Author:
-------
Ranjoy Sen

Purpose:
--------
Documentation file mappings.
"""

import os

from shared.config.constants import (
    ROLES_DOCS_DIR,
    STUDIOS_DOCS_DIR
)

from shared.domain.enums.studio_type_enum import (
    StudioTypeEnum
)

from shared.domain.enums.user_role_type_enum import (
    UserRoleTypeEnum
)

STUDIO_DOCUMENTS = {

    StudioTypeEnum.DATASET_STUDIO:
        os.path.join(
            STUDIOS_DOCS_DIR,
            "dataset_studio.md"
        ),

    StudioTypeEnum.TRAINING_STUDIO:
        os.path.join(
            STUDIOS_DOCS_DIR,
            "training_studio.md"
        ),

    StudioTypeEnum.MODEL_REGISTRY_STUDIO:
        os.path.join(
            STUDIOS_DOCS_DIR,
            "model_registry_studio.md"
        ),

    StudioTypeEnum.VALIDATION_STUDIO:
        os.path.join(
            STUDIOS_DOCS_DIR,
            "validation_studio.md"
        ),

    StudioTypeEnum.PREDICTION_STUDIO:
        os.path.join(
            STUDIOS_DOCS_DIR,
            "prediction_studio.md"
        )
}

# ============================================================
# ROLE DOCUMENTS
# ============================================================

ROLE_DOCUMENTS = {

    UserRoleTypeEnum.DATA_STEWARD:
        os.path.join(
            ROLES_DOCS_DIR,
            "data_steward.md"
        ),

    UserRoleTypeEnum.BUSINESS_ANALYST:
        os.path.join(
            ROLES_DOCS_DIR,
            "business_analyst.md"
        ),

    UserRoleTypeEnum.METADATA_TEAM:
        os.path.join(
            ROLES_DOCS_DIR,
            "metadata_team.md"
        ),

    UserRoleTypeEnum.SME:
        os.path.join(
            ROLES_DOCS_DIR,
            "sme.md"
        ),

    UserRoleTypeEnum.GOVERNANCE_TEAM:
        os.path.join(
            ROLES_DOCS_DIR,
            "governance_team.md"
        ),

    UserRoleTypeEnum.ML_ENGINEER:
        os.path.join(
            ROLES_DOCS_DIR,
            "ml_engineer.md"
        )
}