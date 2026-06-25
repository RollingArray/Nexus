"""
What's New Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders DataLense release
history and enhancements.
"""

import streamlit as st

from apps.documentation_studio.core.documentation_service import (
    get_release_note_document_path,
    get_release_note_navigation_items
)

from apps.documentation_studio.ui.components.documentation_navigation import (
    render_documentation_navigation
)

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)


# ============================================================
# RELEASE NOTES
# ============================================================

def render_release_notes_section():

    navigation_col, content_col = st.columns(
        [1, 4],
        gap="large"
    )

    with navigation_col:

        selected_version = (

            render_documentation_navigation(

                title="Release Notes",

                items=get_release_note_navigation_items(),

                session_key="documentation_release"
            )

        )

    with content_col:

        render_markdown_document(

            get_release_note_document_path(
                selected_version
            )
        )