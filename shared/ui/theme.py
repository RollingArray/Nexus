"""Platform-wide UI customizations."""

import streamlit as st


def apply_platform_theme():
    st.markdown(
        """
        <style>
        #MainMenu { visibility: hidden; }
        header { visibility: hidden; }
        footer { visibility: hidden; }
        </style>
        """,
        unsafe_allow_html=True,
    )
