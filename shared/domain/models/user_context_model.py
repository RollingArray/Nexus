"""
User Model

Author:
-------
Ranjoy Sen

Purpose:
--------
Represents a DataLense user context.

This model is independent of the
authentication mechanism and will
later support enterprise SSO.
"""

from dataclasses import dataclass

from datetime import datetime


# ============================================================
# USER SESSION
# ============================================================
@dataclass(slots=True)
class UserContextModel:

    email: str