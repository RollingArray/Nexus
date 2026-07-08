"""
Dialog Router

Author:
-------
Ranjoy Sen

Purpose:
--------
Centralized dialog rendering across
the platform.

Responsibilities:
-----------------
- Route active dialog requests
- Enforce single-dialog rendering
- Eliminate dialog-specific rendering
  logic from individual screens
"""

from shared.services.dialog_service import (
    close_dialog,
    get_active_dialog
)

from shared.config.constants import (

    DIALOG_DATASET_PREVIEW,

    DIALOG_DATASET_DELETE,

    DIALOG_DATASET_TAGS,

    DIALOG_MODEL_PROMOTE,

    DIALOG_MODEL_TAGS
)

from apps.dataset_studio.ui.components.dataset_preview import (
    render_dataset_preview
)

from apps.dataset_studio.ui.components.dataset_delete_confirmation import (
    render_dataset_delete_confirmation
)

from apps.dataset_studio.ui.components.dataset_tag_manager import (
    render_dataset_tag_manager
)

from apps.model_registry_studio.ui.components.model_promote_confirmation import (
    render_model_promote_confirmation
)

from apps.model_registry_studio.ui.components.model_tag_manager import (
    render_model_tag_manager
)


# ============================================================
# DIALOG ROUTER
# ============================================================

def render_dialog_router():

    active_dialog = (
        get_active_dialog()
    )

    if active_dialog is None:

        return

    try:
        # ========================================================
        # DATASET STUDIO
        # ========================================================

        if active_dialog == DIALOG_DATASET_PREVIEW:

            render_dataset_preview()

        elif active_dialog == DIALOG_DATASET_DELETE:

            render_dataset_delete_confirmation()

        elif active_dialog == DIALOG_DATASET_TAGS:

            render_dataset_tag_manager()

        # ========================================================
        # MODEL REGISTRY STUDIO
        # ========================================================

        elif active_dialog == DIALOG_MODEL_PROMOTE:

            render_model_promote_confirmation()

        elif active_dialog == DIALOG_MODEL_TAGS:

            render_model_tag_manager()
    
    finally:

        close_dialog()