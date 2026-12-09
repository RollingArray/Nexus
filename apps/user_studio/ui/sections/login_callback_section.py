"""
Login Verification Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays the passwordless sign-in verification progress.

Responsibilities:
-----------------
- Explain that corporate identity verification is in progress
- Reassure the user while the callback is processed
"""

import streamlit as st

from shared.config.constants import APP_KEY, APP_NAME


def render_login_callback_section():
    """Render the dedicated identity verification screen."""
    with st.container(key=f"{APP_KEY}-auth-card"):
        st.markdown(
            '<div class="app-auth-overline">'
            "SECURE WORKSPACE ACCESS</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h2 class="app-auth-title">'
            "Verifying your identity</h2>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="app-auth-description">'
            f"We are securely validating your {APP_NAME} account "
            "against the corporate directory. Please wait."
            "</p>",
            unsafe_allow_html=True,
        )
        st.html(
            """
            <style>
                @keyframes nexus-auth-spin {
                    to {
                        transform: rotate(360deg);
                    }
                }

                .nexus-auth-loader {
                    width: 34px;
                    height: 34px;
                    margin: 0 auto 1.2rem auto;
                    border: 3px solid rgba(182, 197, 222, 0.20);
                    border-top-color: #62A8FF;
                    border-right-color: #62A8FF;
                    border-radius: 50%;
                    animation: nexus-auth-spin 0.85s linear infinite;
                }

                @media (prefers-reduced-motion: reduce) {
                    .nexus-auth-loader {
                        animation-duration: 2.5s;
                    }
                }
            </style>

            <div style="margin-top: 2.5rem; text-align: center;">
                <div
                    class="nexus-auth-loader"
                    role="status"
                    aria-label="Verification in progress">
                </div>

                <div style="
                    color: #F5F8FF;
                    font-size: 1.15rem;
                    font-weight: 650;
                    margin-bottom: 0.7rem;
                ">
                    Verifying your corporate identity
                </div>
                <div style="
                    color: #B6C5DE;
                    font-size: 0.88rem;
                    line-height: 1.7;
                ">
                    Please wait while we securely validate your
                    identity against the corporate directory.
                </div>
            </div>
            """
        )
