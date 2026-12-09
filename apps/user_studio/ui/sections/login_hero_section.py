"""
Login Hero Section
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays application branding, product introduction and core capabilities on the login page.

Responsibilities:
-----------------
- Display application and organisation branding
- Present the application introduction
- Display core application capabilities
"""

import streamlit as st

from shared.config.constants import (
    APP_KEY,
    APP_NAME,
    APP_LOGO_PATH,
    ORG_LOGO_PATH,
)


def render_login_hero_section():
    """Render the application login hero section."""

    with st.container(key=f"{APP_KEY}-hero"):
        st.image(APP_LOGO_PATH, width=185)

        st.markdown(
            '<div class="app-overline">'
            "AI-POWERED METADATA CLASSIFICATION"
            "</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<h1 class="app-hero-title">'
            "Bring intelligence and consistency to enterprise data classification."
            "</h1>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<p class="app-hero-description">'
            f"{APP_NAME} combines AI-driven predictions with business-defined "
            "rules to classify enterprise metadata. Identify technical "
            "and non-technical data fields, review model predictions, "
            "and apply consistent classification decisions with "
            "confidence and traceability."
            "</p>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="app-capabilities-heading">'
            "CORE CAPABILITIES</div>",
            unsafe_allow_html=True,
        )

        capabilities = [
            ("◈", "AI-powered metadata classification"),
            ("⚙", "Business-defined rule overrides"),
            ("✓", "Explainable and auditable decisions"),
        ]

        for icon, capability in capabilities:
            st.markdown(
                '<div class="app-capability">'
                f'<span class="app-capability-icon">{icon}</span>'
                f"<span>{capability}</span></div>",
                unsafe_allow_html=True,
            )

        st.markdown(
            '<div class="app-hero-bottom">'
            "INTELLIGENT CLASSIFICATION. CONTROLLED GOVERNANCE."
            "</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<hr style="border:0; border-top:1px solid '
            'rgba(91,160,230,0.4); margin:1.5rem 0 1rem;">',
            unsafe_allow_html=True,
        )

        st.image(ORG_LOGO_PATH, width=125)
