"""
User Session Card
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Collects and validates corporate identity details for passwordless authentication.

Responsibilities:
-----------------
- Load permitted corporate email domains
- Render the username and domain selection form
- Validate the submitted username and domain
- Return the normalized corporate email address
"""

import json
import re
from pathlib import Path

import streamlit as st


AUTH_CONFIG_PATH = (
    Path(__file__).resolve().parents[4]
    / "config"
    / "auth"
    / "authentication.json"
)


def _load_allowed_domains():
    """Load permitted corporate domains from authentication configuration."""

    with AUTH_CONFIG_PATH.open(encoding="utf-8") as config_file:
        settings = json.load(config_file)

    domains = settings.get("allowed_domains", [])

    if (
        not isinstance(domains, list)
        or not domains
        or not all(
            isinstance(domain, str)
            and domain.strip()
            and "@" not in domain
            for domain in domains
        )
    ):
        raise ValueError("Authentication configuration has invalid allowed_domains.")

    return tuple(f"@{domain.strip().lower()}" for domain in domains)


def render_user_session_card():
    """Render the username and configured corporate-domain selection form."""

    domains = _load_allowed_domains()

    st.markdown(
        """
        <style>
        .stButtonGroup button[kind="segmented_controlActive"] {
            background-color: #0F766E !important;
            border-color: #2DD4BF !important;
            color: #FFFFFF !important;
        }

        .stButtonGroup button[kind="segmented_controlActive"] p {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    with st.form("magic_link_request_form", border=False, enter_to_submit=False):
        username = st.text_input(
            "Corporate email username",
            placeholder="firstname.lastname",
        )

        domain = st.segmented_control(
            "Select your corporate domain",
            options=domains,
            default=domains[0],
            selection_mode="single",
            label_visibility="collapsed",
        )

        submitted = st.form_submit_button(
            "Send secure sign-in link",
            use_container_width=True,
            type="primary",
        )

    if not submitted:
        return None

    entered_value = username.strip().lower()

    if not entered_value:
        st.warning("Please enter your corporate email username.")
        return None

    if entered_value.count("@") > 1:
        st.warning("Please enter a valid corporate email address.")
        return None

    if "@" in entered_value:
        normalized_username, entered_domain = entered_value.split("@", 1)
        normalized_domain = f"@{entered_domain}"
    else:
        normalized_username = entered_value
        normalized_domain = domain

    if (
        not re.fullmatch(r"[a-z0-9._-]+", normalized_username)
        or normalized_username.startswith(".")
        or normalized_username.endswith(".")
        or ".." in normalized_username
    ):
        st.warning("Please enter a valid username, for example firstname.lastname.")
        return None

    if normalized_domain not in domains:
        st.warning("Please enter or select a permitted corporate email domain.")
        return None

    return f"{normalized_username}{normalized_domain}"
