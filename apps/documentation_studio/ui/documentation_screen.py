"""
Documentation Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Entry point for Documentation
Studio.
"""

import streamlit as st

# ============================================================
# SERVICES
# ============================================================

from apps.documentation_studio.core.documentation_service import (
    get_section_names
)

# ============================================================
# ENUMS
# ============================================================

from shared.domain.enums.documentation_section_type_enum import (
    DocumentationSectionTypeEnum
)

# ============================================================
# CONFIG
# ============================================================

from shared.config.constants import (
    ICONS
)

# ============================================================
# UI COMPONENTS
# ============================================================

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.ui.components.page_header import (
    render_page_header
)

# ============================================================
# SECTIONS
# ============================================================

from apps.documentation_studio.ui.sections.getting_started_section import (
    render_getting_started_section
)

from apps.documentation_studio.ui.sections.role_guides_section import (
    render_role_guides_section
)

from apps.documentation_studio.ui.sections.workflow_section import (
    render_workflow_section
)

from apps.documentation_studio.ui.sections.studio_guides_section import (
    render_studio_guides_section
)

from apps.documentation_studio.ui.sections.faq_section import (
    render_faq_section
)

from apps.documentation_studio.ui.sections.release_notes_section import (
    render_release_notes_section
)


# ============================================================
# SCREEN
# ============================================================

# ============================================================
# SECTION REGISTRY
# ============================================================

DOCUMENTATION_SECTION_RENDERERS = {

    DocumentationSectionTypeEnum.GETTING_STARTED.value:
        render_getting_started_section,

    DocumentationSectionTypeEnum.USER_ROLES.value:
        render_role_guides_section,

    DocumentationSectionTypeEnum.END_TO_END_WORKFLOW.value:
        render_workflow_section,

    DocumentationSectionTypeEnum.STUDIO_GUIDES.value:
        render_studio_guides_section,

    DocumentationSectionTypeEnum.FAQ.value:
        render_faq_section,

    DocumentationSectionTypeEnum.WHATS_NEW.value:
        render_release_notes_section
}

def render_documentation_screen() -> None:

    # ========================================================
    # PAGE HEADER
    # ========================================================
    render_page_header(

        title=
            "Documentation Studio",

        description=
            (
                "User guides, workflows, "
                "and platform documentation."
            ),
        icon_name=
            ICONS["docs"]

    )

    # ========================================================
    # SECTION
    # ========================================================

    section_name = st.selectbox(

        "Documentation Section",

        options=
            get_section_names()
    )

    # ========================================================
    # ROUTING
    # ========================================================

    renderer = DOCUMENTATION_SECTION_RENDERERS.get(
        section_name
    )

    if renderer is None:

        st.error(
            f"Documentation section '{section_name}' is not registered."
        )

        return

    renderer()

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()