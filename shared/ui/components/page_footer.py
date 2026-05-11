import streamlit as st

from shared.config.constants import (
    APP_VERSION,
    COPYRIGHT_TEXT
)


# ============================================================
# PAGE FOOTER
# ============================================================

def render_page_footer():

    st.markdown(
        """
        <style>

        .page-footer {

            position: sticky;

            bottom: 0;

            z-index: 999;

            background-color: #111827;

            border: 1px solid #262730;

            border-radius: 10px;

            padding: 0.75rem;

            margin-top: 1rem;
        }

        .footer-text {

            color: #9CA3AF;

            text-align: center;

            font-size: 0.85rem;

            line-height: 1.5;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="page-footer">

            <div class="footer-text">

                {COPYRIGHT_TEXT}

                <br>

                AI-assisted operational intelligence platform •
                Version {APP_VERSION}

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )
