"""
Login Form Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders the passwordless sign-in form and handles magic-link requests.

Responsibilities:
-----------------
- Render the corporate email form
- Validate authentication configuration
- Request a passwordless sign-in link
- Display authentication feedback
"""

import logging
import os

import streamlit as st

from shared.config.constants import APP_KEY, APP_NAME
from shared.security.authentication_provider import get_authentication_service
from apps.user_studio.ui.components.user_session_card import (
    render_user_session_card,
)


def render_login_form_section(notice=None):
    """Render the normal passwordless sign-in form."""

    with st.container(key=f"{APP_KEY}-auth-card"):
        st.markdown(
            '<div class="app-auth-overline">'
            "SECURE WORKSPACE ACCESS</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<h2 class="app-auth-title">Sign in to {APP_NAME}.</h2>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<p class="app-auth-description">'
            f"Sign in to your {APP_NAME} workspace using your corporate "
            "email address. No password required."
            "</p>",
            unsafe_allow_html=True,
        )

        if notice:
            st.info(notice)

        email = render_user_session_card()

        if email:
            public_base_url = os.environ.get(
                "AUTH_PUBLIC_BASE_URL", ""
            ).strip()

            if not public_base_url:
                st.error(
                    "Authentication is not fully configured. "
                    "Please contact the application administrator."
                )
            else:
                try:
                    with st.spinner("Sending secure sign-in link..."):
                        get_authentication_service().request_magic_link(
                            email=email,
                            verification_base_url=public_base_url,
                        )

                    st.success(
                        "If this address is eligible, a secure sign-in "
                        "link has been sent. Check your inbox."
                    )
                except Exception:
                    logging.getLogger(__name__).exception(
                        "Failed to request or deliver magic sign-in link."
                    )
                    st.error(
                        "We could not send the sign-in link. "
                        "Please check the address or try again later."
                    )

        st.markdown(
            """
            <div class="app-auth-note">
                <span class="app-lock">♙</span>
                <span>
                    <strong>Passwordless authentication</strong><br>
                    A one-time sign-in link will be sent to your
                    corporate email address. Your account remains
                    protected.
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )
