import streamlit as st

from apps.training_studio.core.training_state import (
    get_training_results
)

from apps.training_studio.ui.components.training_empty_state import (
    render_training_empty_state
)

from apps.training_studio.ui.components.training_diagnostics import (
    render_training_diagnostics
)

from apps.training_studio.ui.components.training_save_model import (
    render_training_save_model
)

from shared.config.constants import (
    MATERIAL_ICONS
)


# ============================================================
# TRAINING RESULTS
# ============================================================

def render_training_results():

    results = (
        get_training_results()
    )

    # ========================================================
    # EMPTY STATE
    # ========================================================

    if not results:

        render_training_empty_state()

        return

    # ========================================================
    # SUCCESS
    # ========================================================

    st.success(
        "Model trained successfully.",
        icon=MATERIAL_ICONS["success"]
    )

    # ========================================================
    # DIAGNOSTICS
    # ========================================================

    render_training_diagnostics(
        results
    )

    # ========================================================
    # SAVE MODEL
    # ========================================================

    render_training_save_model(
        results
    )