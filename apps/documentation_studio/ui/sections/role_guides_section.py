"""
Role Guides Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders role-based
documentation.
"""

import streamlit as st

from apps.documentation_studio.core.documentation_service import (
    get_role_document_path,
    get_role_navigation_items
)

from apps.documentation_studio.ui.components.documentation_navigation import (
    render_documentation_navigation
)

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)

from shared.domain.enums.user_role_type_enum import (
    UserRoleTypeEnum
)


# ============================================================
# ROLE GUIDES
# ============================================================

def render_role_guides_section():

    navigation_col, content_col = st.columns(
        [1, 4],
        gap="large"
    )

    with navigation_col:

        selected_role = (
            render_documentation_navigation(

                title="Choose Your Role",

                items=get_role_navigation_items(),

                session_key="documentation_role"
            )
        )

    role = UserRoleTypeEnum(
        selected_role
    )

    with content_col:

        render_markdown_document(

            get_role_document_path(
                role
            )
        )