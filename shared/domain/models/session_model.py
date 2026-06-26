"""
Session Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents an active DataLense
user session.

A new session is created every
time a user starts DataLense.

The session is independent of
the authentication mechanism
and will later support
enterprise SSO.
"""

from dataclasses import dataclass

from datetime import datetime


# ============================================================
# SESSION
# ============================================================

@dataclass(slots=True)
class SessionModel:

    session_id: str

    user_id: str

    started_on: datetime

    last_activity_on: datetime