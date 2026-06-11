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

# ============================================================
# DELETE CONFIRMATION
# ============================================================

def render_dataset_delete_confirmation():

    file_path = st.session_state.get(
        "confirm_delete"
    )

    dataset_name = st.session_state.get(
        "delete_name"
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
            """
        )

        c1, c2 = st.columns(2)

        # ====================================================
        # CONFIRM DELETE
        # ====================================================

        with c1:

            if st.button(

                "🗑 Yes, Delete",

                use_container_width=True
            ):

                soft_delete_dataset(
                    file_path
                )

                st.success(
                    "Dataset deleted."
                )

                st.session_state.pop(
                    "confirm_delete",
                    None
                )

                st.session_state.pop(
                    "delete_name",
                    None
                )

                st.rerun()

        # ====================================================
        # CANCEL
        # ====================================================

        with c2:

            if st.button(

                "Cancel",

                use_container_width=True
            ):

                st.session_state.pop(
                    "confirm_delete",
                    None
                )

                st.session_state.pop(
                    "delete_name",
                    None
                )

                st.rerun()