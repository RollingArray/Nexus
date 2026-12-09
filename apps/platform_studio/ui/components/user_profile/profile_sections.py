"""
Profile Sections
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders the read-only identity and organisation sections of the user profile.

Responsibilities:
-----------------
- Display identity attributes
- Display organisation attributes
- Render grouped profile information
"""

import streamlit as st

from apps.platform_studio.ui.components.user_profile.profile_fields import (
    IDENTITY_FIELDS,
    ORGANISATION_FIELDS,
    get_profile_value,
)


def _render_group(title: str, fields: tuple, profile: dict) -> None:
    st.subheader(title)

    for field, label in fields:
        st.caption(label)
        st.write(get_profile_value(profile, field))


def render_profile_sections(profile: dict) -> None:
    """Render identity and organisation details."""
    identity_column, organisation_column = st.columns(2)

    with identity_column:
        _render_group("Identity", IDENTITY_FIELDS, profile)

    with organisation_column:
        _render_group("Organisation", ORGANISATION_FIELDS, profile)
