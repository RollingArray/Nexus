"""
Sensitivity Label Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Reads the Microsoft Purview
Sensitivity Label embedded
within an Excel workbook.

Responsibilities:
-----------------
- Read workbook metadata
- Extract Purview label identifier
- Resolve the business label
- Hide Office XML implementation
"""

from io import BytesIO
from zipfile import ZipFile
import xml.etree.ElementTree as ET

from shared.domain.enums.sensitivity_label_enum import SensitivityLabel

# ============================================================
# SENSITIVITY LABEL SERVICE
# ============================================================


class SensitivityLabelService:

    LABEL_INFO_XML = "docMetadata/LabelInfo.xml"

    NAMESPACE = {"clbl": "http://schemas.microsoft.com/office/2020/mipLabelMetadata"}

    # ========================================================
    # READ LABEL
    # ========================================================

    def read_label(self, uploaded_file) -> SensitivityLabel | None:

        if uploaded_file is None:

            return None

        try:

            uploaded_file.seek(0)

            with ZipFile(BytesIO(uploaded_file.read())) as workbook:

                if self.LABEL_INFO_XML not in workbook.namelist():

                    return None

                xml = workbook.read(self.LABEL_INFO_XML)

            root = ET.fromstring(xml)

            label = root.find("clbl:label", self.NAMESPACE)

            if label is None:

                return None

            label_id = label.attrib.get("id")

            return SensitivityLabel.from_label_id(label_id)

        except Exception:

            return None
