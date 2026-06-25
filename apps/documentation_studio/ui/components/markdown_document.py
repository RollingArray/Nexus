"""
Markdown Document Renderer

Author:
-------
Ranjoy Sen

Purpose:
--------
Professional documentation
renderer for Documentation
Studio.
"""

import streamlit as st

from shared.utils.markdown_utils import (
    load_markdown_file
)

from shared.config.constants import (
    DOCUMENTATION_VERSION
)


# ============================================================
# DOCUMENTATION STYLE
# ============================================================

def _apply_documentation_style():

    st.markdown(
        """
        <style>

        .dl-doc {

            max-width: 1200px;

            margin: auto;
        }

        .dl-doc h1 {

            color: #2563EB;

            font-size: 2rem;

            font-weight: 700;

            border-bottom: 2px solid #2563EB;

            padding-bottom: 0.5rem;

            margin-bottom: 1rem;
        }

        .dl-doc h2 {

            color: #60A5FA;

            margin-top: 2rem;
        }

        .dl-doc h3 {

            color: #93C5FD;
        }

        .dl-doc p {

            line-height: 1.7;
        }

        .dl-doc blockquote {

            border-left: 4px solid #2563EB;

            padding-left: 1rem;

            color: #9CA3AF;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# DOCUMENT HEADER
# ============================================================

def _render_document_header():

    c1, c2 = st.columns(
        [8, 2]
    )

    with c1:

        st.caption(
            "DataLense Documentation"
        )

    with c2:

        st.caption(
            f"Version {DOCUMENTATION_VERSION}"
        )

    st.divider()

# ============================================================
# MARKDOWN DOCUMENT
# ============================================================

def render_markdown_document(
    file_path: str
):

    _apply_documentation_style()

    _render_document_header()

    markdown_content = (
        load_markdown_file(
            file_path
        )
    )

    st.markdown(
        markdown_content
    )