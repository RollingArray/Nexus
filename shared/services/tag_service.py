"""
Tag Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Centralized platform-wide tag management.

Responsibilities:
-----------------
- Load available tags
- Add new tags
- Persist tag catalog
"""

from shared.config.constants import (
    TAG_CATALOG_PATH
)
from shared.config.storage import (
    load_json,
    save_json
)




# ============================================================
# LOAD TAGS
# ============================================================

def load_tags():

    tags = load_json(
        TAG_CATALOG_PATH
    )

    return sorted(tags)


# ============================================================
# ADD TAG
# ============================================================

def add_tag(
    tag
):

    tag = tag.strip()

    if not tag:

        return

    tags = load_tags()

    if tag not in tags:

        tags.append(tag)

        save_json(

            TAG_CATALOG_PATH,

            sorted(tags)
        )

# ============================================================
# DELETE TAG
# ============================================================

def delete_tag(
    tag
):

    tags = load_tags()

    tags = [

        existing_tag

        for existing_tag in tags

        if existing_tag != tag
    ]

    save_json(

        TAG_CATALOG_PATH,

        sorted(tags)
    )