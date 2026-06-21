import streamlit as st

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.guideline import (
    render_guideline
)

from shared.config.constants import (
    MATERIAL_ICONS
)

# ============================================================
# MODEL REGISTRATION
# ============================================================

def render_training_save_model(
    results
):

    if not results:

        return

    with st.container(border=True):

        render_section_title(

            "⚙️ Model Registration",

            """
            Persist trained model artifacts
            and make them available for
            validation, comparison, and
            deployment workflows.
            """
        )

        render_guideline(

            title="Before Registering",

            items=[

                "Review model performance metrics.",

                "Validate safety and automation risk.",

                "Compare against existing production models.",

                "Only promote validated models to production."
            ]
        )

        if st.button(

            "Register Model",

            use_container_width=True,

            type="primary",

            icon=MATERIAL_ICONS["registry"]
        ):

            paths = results["save_model"]()

            st.success(
                "Model registered successfully.",
                icon=MATERIAL_ICONS["success"]
            )

            st.caption(
                f"Registry Location: {paths['model_dir']}"
            )

            st.button(

                "Open Model Registry",

                type="primary",

                use_container_width=True,

                icon=MATERIAL_ICONS["view"],

                on_click=lambda:

                st.session_state.update(
                    {
                        "active_page":
                        "Model Registry Studio"
                    }
                )
            )