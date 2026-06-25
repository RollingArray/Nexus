"""
Documentation Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides access to Documentation
Studio content including sections,
roles, workflows, studio guides,
FAQ entries, and release notes.
"""


from shared.domain.enums.studio_type_enum import StudioTypeEnum
from shared.domain.enums.user_role_type_enum import (
    UserRoleTypeEnum
)

from shared.domain.enums.documentation_section_type_enum import (
    DocumentationSectionTypeEnum
)


from apps.documentation_studio.core.documentation_registry import (
    ROLE_DOCUMENTS,
    STUDIO_DOCUMENTS
)

from pathlib import Path

from shared.domain.models.documentation_navigation_item_model import (
    DocumentationNavigationItemModel
)

from shared.domain.enums.user_role_type_enum import (
    UserRoleTypeEnum
)

from shared.domain.enums.studio_type_enum import (
    StudioTypeEnum
)

from shared.config.constants import (
    RELEASE_NOTES_DOCS_DIR,
    RELEASE_NOTES_VERSIONS_DIR
)

# ============================================================
# ROLE NAVIGATION
# ============================================================

def get_role_navigation_items(
) -> list[
    DocumentationNavigationItemModel
]:

    return [

        DocumentationNavigationItemModel(

            key=role.value,

            title=role.value

        )

        for role in UserRoleTypeEnum
    ]

# ============================================================
# STUDIO NAVIGATION
# ============================================================

def get_studio_navigation_items(
) -> list[
    DocumentationNavigationItemModel
]:

    return [

        DocumentationNavigationItemModel(

            key=studio.value,

            title=studio.value

        )

        for studio in StudioTypeEnum
    ]

# ============================================================
# RELEASE NOTE NAVIGATION
# ============================================================

def get_release_note_navigation_items(
) -> list[
    DocumentationNavigationItemModel
]:

    documents = sorted(

        Path(
            RELEASE_NOTES_VERSIONS_DIR
        ).glob("*.md"),

        reverse=True
    )

    return [

        DocumentationNavigationItemModel(

            key=document.stem,

            title=f"Version {document.stem}"

        )

        for document in documents
    ]

# ============================================================
# RELEASE NOTE DOCUMENT
# ============================================================

def get_release_note_document_path(
    version: str
) -> str:

    return str(

        Path(
            RELEASE_NOTES_VERSIONS_DIR
        )

        /

        f"{version}.md"
    )

# ============================================================
# STUDIO DOCUMENT
# ============================================================
def get_studio_document_path(
    studio: StudioTypeEnum
) -> str:

    return STUDIO_DOCUMENTS.get(
        studio
    )

# ============================================================
# ROLE DOCUMENT
# ============================================================

def get_role_document_path(
    role: UserRoleTypeEnum
) -> str:

    return ROLE_DOCUMENTS.get(
        role
    )



# ============================================================
# GET SECTION NAMES
# ============================================================

def get_section_names():

    return [

        section.value

        for section in
        DocumentationSectionTypeEnum
    ]



# ============================================================
# GET ROLE NAMES
# ============================================================

def get_role_names():

    return [

        role.value

        for role in
        UserRoleTypeEnum
    ]
