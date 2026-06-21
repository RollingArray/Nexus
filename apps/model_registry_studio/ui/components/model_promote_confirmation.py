"""
Model Promote Confirmation

Author:
-------
Ranjoy Sen

Purpose:
--------
Confirms promotion of a model to the
active deployment target.

Responsibilities:
-----------------
- Confirm model promotion
- Execute active model assignment
- Prevent accidental deployment changes
"""

import streamlit as st

from apps.model_registry_studio.core.registry_service import (
    set_active_model
)

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.services.dialog_service import (
    get_dialog_payload,
    close_dialog
)


# ============================================================
# PROMOTE CONFIRMATION
# ============================================================

@st.dialog(
    "⚙️ Confirm Model Promotion"
)
def render_model_promote_confirmation():

    payload = (
        get_dialog_payload()
    )

    if not payload:

        return

    model_id = (
        payload.get(
            "model_id"
        )
    )

    if not model_id:

        return

    st.warning(
        f"""
        You are about to promote:

        {model_id}

        This model will become the active
        deployment target for runtime
        predictions.
        """,
        icon=MATERIAL_ICONS["warning"]
    )

    c1, c2 = st.columns(2)

    # ========================================================
    # CONFIRM
    # ========================================================

    with c1:

        if st.button(

            "Confirm",

            type="primary",

            use_container_width=True,  

            icon=MATERIAL_ICONS["confirm"]
        ):

            set_active_model(
                model_id
            )

            close_dialog()

            st.rerun()

    # ========================================================
    # CANCEL
    # ========================================================

    with c2:

        if st.button(

            "Cancel",

            type="secondary",

            use_container_width=True,

            icon=MATERIAL_ICONS["close"]
        ):

            close_dialog()

            st.rerun()