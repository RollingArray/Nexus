
import streamlit as st

from apps.model_registry_studio.core.registry_service import (
    set_active_model
)

from apps.model_registry_studio.ui.components.model_tag_manager import render_model_tag_manager
from shared.ui.components.section_title import (
    render_section_title
)
from shared.ui.components.tag_pills import render_tag_pills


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

    if "active_model" not in st.session_state:

        st.session_state.active_model = None

    with st.container(border=True):

        # ====================================================
        # SECTION TITLE
        # ====================================================

        render_section_title(

            "⚙️ Registered Models",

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
                """
            )

            return

        # ====================================================
        # TABLE HEADER
        # ====================================================

        header = st.columns(
            [4, 3, 3, 2, 2, 2, 2]
        )

        header[0].markdown(
            "**Model ID**"
        )

        header[1].markdown(
            "**Pipeline**"
        )

        header[2].markdown(
            "**Tags**"
        )

        header[3].markdown(
            "**Accuracy**"
        )

        header[4].markdown(
            "**Created**"
        )

        header[5].markdown(
            "**Deployment**"
        )

        header[6].markdown(
            "**Actions**"
        )

        row_separator()

        # ====================================================
        # MODEL ROWS
        # ====================================================

        for idx, row in df.iterrows():

            cols = st.columns(
                [4, 3, 3, 2, 2, 2, 2]
            )

            # -----------------------------------------------
            # MODEL ID
            # -----------------------------------------------

            cols[0].markdown(
                f"""
                <span style='font-size:13px'>
                {row['model_id']}
                </span>
                """,
                unsafe_allow_html=True
            )

            # -----------------------------------------------
            # PIPELINE
            # -----------------------------------------------

            cols[1].markdown(
                f"""
                <span style='font-size:13px'>
                {row['pipeline']}
                </span>
                """,
                unsafe_allow_html=True
            )

            # -----------------------------------------------
            # TAGS
            # -----------------------------------------------

            tags = row.get(
                "tags",
                []
            )

            if tags:

                with cols[2]:

                    render_tag_pills(
                        tags
                    )

            else:

                cols[2].caption(
                    "No Tags Found"
                )

            # -----------------------------------------------
            # ACCURACY
            # -----------------------------------------------

            cols[3].markdown(
                f"""
                <span style='font-size:13px'>
                {row['accuracy'] * 100:.2f}%
                </span>
                """,
                unsafe_allow_html=True
            )

            # -----------------------------------------------
            # CREATED DATE
            # -----------------------------------------------

            cols[4].markdown(
                f"""
                <span style='font-size:13px'>
                {row['created_at']}
                </span>
                """,
                unsafe_allow_html=True
            )

            # -----------------------------------------------
            # DEPLOYMENT STATUS
            # -----------------------------------------------

            is_active = row.get(
                "is_active",
                False
            )

            if is_active:

                cols[5].success(
                    "Active"
                )

            else:

                if cols[5].button(

                    "Promote",

                    key=f"active_{idx}",

                    use_container_width=True
                ):

                    if (
                        row["model_id"]
                        ==
                        st.session_state.get(
                            "active_model"
                        )
                    ):

                        st.info(
                            "Model is already active."
                        )

                    else:

                        set_active_model(
                            row["model_id"]
                        )

                        st.session_state.active_model = (
                            row["model_id"]
                        )

                        st.success(
                            f"""
                            Active deployment updated
                            to {row['model_id']}
                            """
                        )
            # -----------------------------------------------
            # ACTIONS
            # -----------------------------------------------

            if cols[6].button(

                "🏷 Tags",

                key=f"tags_{idx}",

                use_container_width=True
            ):

                st.session_state[
                    "selected_model_for_tags"
                ] = row["model_id"]

                render_model_tag_manager(
                    registry
                )

            row_separator()
        
        # ====================================================
        # MODEL 
        # ====================================================
        