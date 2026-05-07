import streamlit as st


def render_model_selector(df):

    with st.container(border=True):
        st.markdown("### ⚖️ Compare Models")
        
        model_options = df["model_id"].tolist()

        def get_model_path(mid):
            return df[df["model_id"] == mid].iloc[0]["path"]

        colA, colB = st.columns(2)

        with colA:
            if "model_a" not in st.session_state:
                st.session_state["model_a"] = model_options[0]

            model_a = st.selectbox("Model A", model_options)

        with colB:
            model_b = st.selectbox(
                "Model B",
                ["-- Select Model --"] + model_options
            )

        return model_a, model_b, get_model_path
