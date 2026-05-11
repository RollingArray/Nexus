import streamlit as st


# ============================================================
# SIDEBAR STYLING
# ============================================================

def inject_sidebar_styles():

    st.markdown(
        """
        <style>

        section[data-testid="stSidebar"] {

            background-color: #111827;

            border-right: 1px solid #262730;
        }

        section[data-testid="stSidebar"] .block-container {

            padding-top: 1rem;

            padding-bottom: 1rem;
        }

        section[data-testid="stSidebar"] > div:first-child {

            display: flex;

            flex-direction: column;

            height: 100vh;
        }

        .sidebar-bottom {

            margin-top: auto;

            padding-top: 1rem;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
