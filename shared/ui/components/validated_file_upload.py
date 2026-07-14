"""
Validated File Upload

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides a reusable enterprise
file upload component for
the platform.

Responsibilities:
-----------------
- Render file upload control
- Restrict supported file types
- Validate Microsoft Purview
  Sensitivity Labels
- Return validated files
"""

import streamlit as st

from shared.config.constants import APP_NAME
from shared.services.sensitivity_label_service import SensitivityLabelService

from shared.domain.enums.sensitivity_action_enum import SensitivityAction

# ============================================================
# VALIDATED FILE UPLOAD
# ============================================================


def render_validated_file_upload(
    key: str,
    label: str = (
        "Please upload an Excel (.xlsx) file. " "All other file types will be rejected."
    ),
    file_types: list[str] | None = None,
    accept_multiple_files: bool = False,
):

    if file_types is None:

        file_types = ["xlsx"]

    # ========================================================
    # FILE UPLOAD
    # ========================================================

    uploaded = st.file_uploader(
        label, type=file_types, accept_multiple_files=accept_multiple_files, key=key
    )

    if not uploaded:

        return None

    # ========================================================
    # NORMALIZE
    # ========================================================

    uploaded_files = uploaded if accept_multiple_files else [uploaded]

    validated_files = []

    service = SensitivityLabelService()

    # ========================================================
    # VALIDATE FILES
    # ========================================================

    for file in uploaded_files:

        label = service.read_label(file)

        if label is None:

            st.error(f"""
                Unable to validate the Microsoft
                Purview Sensitivity Label for:

                {file.name}
                """)

            return None

        if label.action != SensitivityAction.ALLOW:

            st.error(f"""
                Upload rejected.

                File:
                {file.name}

                Microsoft Purview
                Sensitivity Label:

                {label.display_name}

                Only workbooks
                classified as
                'NO TECH DATA'
                can be processed
                by {APP_NAME}.
                """)

            return None

        validated_files.append(file)

    # ========================================================
    # SUCCESS
    # ========================================================

    st.success(f"""
        Microsoft Purview Sensitivity Label verified.

        Classification: {label.display_name}

        Upload approved for processing.
        """)

    # ========================================================
    # RETURN
    # ========================================================

    if accept_multiple_files:

        return validated_files

    return validated_files[0]
