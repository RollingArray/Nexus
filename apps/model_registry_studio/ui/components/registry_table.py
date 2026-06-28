"""
Model Registry Table

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays registered models and
supports deployment governance
operations.

Responsibilities:
-----------------
- Display registered model inventory
- Surface model metadata and tags
- Show deployment status
- Initiate model promotion workflows
- Launch model tag management
- Provide model lifecycle visibility
"""

import streamlit as st

from shared.services.dialog_service import (
    open_dialog
)

from shared.config.constants import (

    DIALOG_MODEL_PROMOTE,

    DIALOG_MODEL_TAGS,

    MATERIAL_ICONS
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.tag_pills import (
    render_tag_pills
)
from shared.utils.datetime_utils import (
    format_local_datetime
)


# ============================================================
# ROW SEPARATOR
# ============================================================

def row_separator():

    st.markdown(
        """
        <div
            style="
                height:1px;
                background:#374151;
                margin:4px 0;
            "
        ></div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# MODEL REGISTRY TABLE
# ============================================================

def render_registry_table(
    df,
    registry
):

    with st.container(border=True):

        # ====================================================
        # SECTION TITLE
        # ====================================================

        render_section_title(

            "Registered Models",

            """
            Review available model versions,
            deployment readiness, and active
            production assignments across the
            DataLense platform. Use the Promote button to designate
            a model as the active deployment target for runtime
            inference and predictions. Only one model can be active at a time.
            """
        )

        # ====================================================
        # EMPTY STATE
        # ====================================================

        if df.empty:

            st.info(
                """
                No registered models available.
                Train and register a model to begin
                deployment management.
                """,
                icon=MATERIAL_ICONS["info"]
            )

            return

        # ====================================================
        # TABLE HEADER
        # ====================================================

        header = st.columns(
            [3, 3, 2, 2, 2, 2]
        )

        header[0].markdown(
            "**Model Pipeline**"
        )

        header[1].markdown(
            "**Tags**"
        )

        header[2].markdown(
            "**Accuracy**"
        )

        header[3].markdown(
            "**Created**"
        )

        header[4].markdown(
            "**Deployment**"
        )

        header[5].markdown(
            "**Actions**"
        )

        row_separator()

        # ====================================================
        # MODEL ROWS
        # ====================================================

        for idx, row in df.iterrows():

            cols = st.columns(
                [3, 3, 2, 2, 2, 2]
            )

            # ====================================================
            # PIPELINE
            # ====================================================

            cols[0].markdown(
                f"""
                <span style='font-size:13px'>
                {row['pipeline']}
                </span>
                """,
                unsafe_allow_html=True
            )

            # ====================================================
            # TAGS
            # ====================================================

            tags = row.get(
                "tags",
                []
            )

            if tags:

                with cols[1]:

                    render_tag_pills(
                        tags
                    )

            else:

                cols[1].caption(
                    "No Tags Found"
                )

            # ====================================================
            # ACCURACY
            # ====================================================

            cols[2].markdown(
                f"""
                <span style='font-size:13px'>
                {row['accuracy'] * 100:.2f}%
                </span>
                """,
                unsafe_allow_html=True
            )

            # ====================================================
            # CREATED DATE
            # ====================================================

            cols[3].markdown(
                f"""
                <span style='font-size:13px'>
                {
                    format_local_datetime(
                        row['created_at']
                    )
                }
                </span>
                """,
                unsafe_allow_html=True
            )

            # ====================================================
            # DEPLOYMENT STATUS
            # ====================================================

            is_active = row.get(
                "is_active",
                False
            )

            if is_active:

                with cols[4]:

                    st.success(
                        "Deployed",
                        icon=MATERIAL_ICONS["deploy"]
                    )

            else:

                if cols[4].button(

                    "Promote",

                    key=f"active_{idx}",

                    icon=MATERIAL_ICONS["production"],

                    type="primary",

                    use_container_width=True,
                ):

                    open_dialog(

                        DIALOG_MODEL_PROMOTE,

                        payload={

                            "model_id":
                                row["model_id"]
                        }
                    )

                    st.rerun()
            # ====================================================
            # ACTIONS
            # ====================================================

            if cols[5].button(

                "Tags",

                key=f"tags_{idx}",

                icon=MATERIAL_ICONS["add"],

                type="primary",

                use_container_width=True,
            ):

                open_dialog(

                    DIALOG_MODEL_TAGS,

                    payload={

                        "model_id":
                            row["model_id"],

                        "registry":
                            registry
                    }
                )

                st.rerun()
        