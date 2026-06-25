"""
FAQ Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders frequently asked
questions about DataLense.
"""

from shared.config.constants import (
    FAQ_DOC
)

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)

# ============================================================
# FAQ SECTION
# ============================================================

def render_faq_section():

    render_markdown_document(
        FAQ_DOC
    )