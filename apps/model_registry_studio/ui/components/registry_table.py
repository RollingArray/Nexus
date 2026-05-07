import streamlit as st
from apps.model_registry_studio.core.registry_service import set_active_model

def row_separator():
    st.markdown(
            "<div style='height:1px;background:#444;margin:4px 0'></div>",
            unsafe_allow_html=True
        )
    
def render_registry_table(df):

    # Ensure active model is in session
    if "active_model" not in st.session_state:
        st.session_state["active_model"] = None

    with st.container(border=True):

        st.markdown("### 📋 Available Models")

        # ===========================
        # HEADER
        # ===========================
        header = st.columns([5, 2, 2, 2, 2])

        header[0].markdown("**Model ID**")
        header[1].markdown("**Algorithm**")
        header[2].markdown("**Accuracy**")
        header[3].markdown("**Created At**")
        header[4].markdown("**Status / Action**")

        # ===========================
        # ROW SEPARATOR
        # ===========================
        row_separator()

        # ===========================
        # ROWS
        # ===========================
        for idx, row in df.iterrows():

            cols = st.columns([5, 2, 2, 2, 2])

            # Compact text
            cols[0].markdown(f"<span style='font-size:13px'>{row['model_id']}</span>", unsafe_allow_html=True)
            cols[1].markdown(f"<span style='font-size:13px'>{row['algorithm']}</span>", unsafe_allow_html=True)
            cols[2].markdown(f"<span style='font-size:13px'>{row['accuracy']*100:.2f}%</span>", unsafe_allow_html=True)
            cols[3].markdown(f"<span style='font-size:13px'>{row['created_at']}</span>", unsafe_allow_html=True)

            # ===========================
            # STATUS / ACTION
            # ===========================
            is_active = row.get("is_active", False)

            if is_active:
                cols[4].markdown(
                    "<span style='color:#00c853;font-size:13px'>🟢 ACTIVE</span>",
                    unsafe_allow_html=True
                )

            else:
                if cols[4].button("Set Active", key=f"active_{idx}"):

                    # Prevent redundant update
                    if row["model_id"] == st.session_state.get("active_model"):
                        st.info("Already active")
                    else:
                        set_active_model(row["model_id"])
                        st.session_state["active_model"] = row["model_id"]

                        st.success(f"{row['model_id']} set as active")

                        st.rerun()

            # ===========================
            # ROW SEPARATOR
            # ===========================
            row_separator()
