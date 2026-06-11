import streamlit as st

from apps.model_registry_studio.core.registry_service import (
    set_active_model
)

from shared.ui.components.section_title import (
    render_section_title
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
    df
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
            [5, 2, 2, 2, 2]
        )

        header[0].markdown("**Model ID**")

        header[1].markdown("**Algorithm**")

        header[2].markdown("**Accuracy**")

        header[3].markdown("**Created**")

        header[4].markdown("**Deployment**")

        row_separator()

        # ====================================================
        # MODEL ROWS
        # ====================================================

        for idx, row in df.iterrows():

            cols = st.columns(
                [5, 2, 2, 2, 2]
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
            # ALGORITHM
            # -----------------------------------------------

            cols[1].markdown(
                f"""
                <span style='font-size:13px'>
                {row['algorithm']}
                </span>
                """,
                unsafe_allow_html=True
            )

            # -----------------------------------------------
            # ACCURACY
            # -----------------------------------------------

            cols[2].markdown(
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

            cols[3].markdown(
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

                cols[4].success(
                    "Active"
                )

            else:

                if cols[4].button(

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

                        st.rerun()

            row_separator()