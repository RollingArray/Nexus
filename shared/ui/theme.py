"""
Platform Theme

Author:
-------
Ranjoy Sen

Purpose:
--------
Applies platform-wide UI customizations.

Responsibilities:
-----------------
- Hide Streamlit branding
- Hide Streamlit header
- Apply platform styling
"""

import streamlit as st

from shared.services.browser_storage_service import (
    BrowserStorageService
)

# ============================================================
# APPLY PLATFORM THEME
# ============================================================

def apply_platform_theme():

    st.markdown(
        """
        <style>

        #MainMenu {
            visibility: hidden;
        }

        header {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }

        </style>
        """,
        unsafe_allow_html=True
    )