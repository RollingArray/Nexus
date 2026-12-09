"""
Profile Fields
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines the corporate directory attributes displayed in the user profile.

Responsibilities:
-----------------
- Define profile field metadata
- Provide labels and groupings for directory attributes
"""

IDENTITY_FIELDS = (
    ("userId", "Employee ID"),
    ("firstName", "First name"),
    ("lastName", "Last name"),
    ("fullName", "Full name"),
    ("email", "Email"),
)

ORGANISATION_FIELDS = (
    ("designation", "Designation"),
    ("department", "Department"),
    ("company", "Company"),
    ("country", "Country"),
    ("manager", "Manager"),
)


def get_profile_value(profile: dict, field: str) -> str:
    """Return a safe display value."""
    value = profile.get(field)

    if not isinstance(value, str) or not value.strip():
        return "Not available"

    return value.strip()
