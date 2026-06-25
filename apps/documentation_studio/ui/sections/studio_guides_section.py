"""
Studio Guides Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders studio-specific
documentation.
"""

import streamlit as st

from apps.documentation_studio.core.documentation_service import (
    get_studio_document_path,
    get_studio_navigation_items
)

from apps.documentation_studio.ui.components.documentation_navigation import (
    render_documentation_navigation
)

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)

from shared.domain.enums.studio_type_enum import (
    StudioTypeEnum
)


# ============================================================
# STUDIO GUIDES
# ============================================================

def render_studio_guides_section():

    navigation_col, content_col = st.columns(
        [1, 4],
        gap="large"
    )

    with navigation_col:

        selected_studio = (
            render_documentation_navigation(

                title="Studios",

                items=get_studio_navigation_items(),

                session_key="documentation_studio"
            )
        )

    studio = StudioTypeEnum(
        selected_studio
    )

    with content_col:

        render_markdown_document(

            get_studio_document_path(
                studio
            )
        )