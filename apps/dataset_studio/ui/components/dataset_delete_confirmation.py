"""
Dataset Delete Confirmation Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides controlled soft-delete confirmation
workflow for registered datasets.

Features:
---------
- Delete confirmation dialog
- Soft delete execution
- Session state cleanup
"""

import streamlit as st

from apps.dataset_studio.core.dataset_lifecycle import (
    soft_delete_dataset
)
from shared.config.constants import (
    MATERIAL_ICONS
)
from shared.services.dialog_service import (
    get_dialog_payload,
    close_dialog
)

# ============================================================
# DELETE CONFIRMATION
# ============================================================

@st.dialog(
    "⚙️ Confirm Dataset Delete"
)
def render_dataset_delete_confirmation():

    payload = (
        get_dialog_payload()
    )

    if not payload:

        return

    file_path = (
        payload["file_path"]
    )

    dataset_name = (
        payload["dataset_name"]
    )

    dataset_id = (
        payload["dataset_id"]
    )

    if not file_path:

        return

    with st.container(border=True):

        st.warning(

            f"""
            Are you sure you want to delete
            '{dataset_name}'?

            The dataset will be soft deleted and
            can be recovered from metadata if required.
            """,
            icon=MATERIAL_ICONS["warning"]
        )

        c1, c2 = st.columns(2)

        # ====================================================
        # CONFIRM DELETE
        # ====================================================

        with c1:

            if st.button(

                "Yes, Delete",

                type="primary",

                use_container_width=True,

                icon=MATERIAL_ICONS["delete"]
            ):

                soft_delete_dataset(
                    file_path
                )

                st.success(
                    "Dataset deleted.",
                    icon=MATERIAL_ICONS["success"]
                )

                close_dialog()

                st.rerun()

        # ====================================================
        # CANCEL
        # ====================================================

        with c2:

            if st.button(

                "Cancel",

                type="secondary",

                use_container_width=True,

                icon=MATERIAL_ICONS["close"]
            ):

                close_dialog()

                st.rerun()