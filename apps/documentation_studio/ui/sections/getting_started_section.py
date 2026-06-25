"""
Getting Started Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders DataLense onboarding
guidance for new users.
"""

from shared.config.constants import (
    GETTING_STARTED_DOC
)

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)

# ============================================================
# GETTING STARTED SECTION
# ============================================================

def render_getting_started_section():

    render_markdown_document(
        GETTING_STARTED_DOC
    )