"""
User Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents a platform user.

This model is independent of the
authentication mechanism and will
later support enterprise SSO.
"""

from dataclasses import dataclass

from datetime import datetime

# ============================================================
# USER
# ============================================================


@dataclass(slots=True)
class UserModel:

    user_id: str

    email: str

    display_name: str | None = None

    created_on: datetime | None = None

    last_login: datetime | None = None

    # Optional verified corporate directory profile.
    ad_profile: dict[str, str] | None = None
