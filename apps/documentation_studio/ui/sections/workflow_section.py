"""
Workflow Section

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders the DataLense
end-to-end workflow.
"""

import os

from apps.documentation_studio.ui.components.markdown_document import (
    render_markdown_document
)
from shared.config.constants import WORKFLOW_DOCS

# ============================================================
# WORKFLOW SECTION
# ============================================================

def render_workflow_section():

    render_markdown_document(
        WORKFLOW_DOCS
    )