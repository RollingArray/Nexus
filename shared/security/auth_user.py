"""Authenticated user identity contract."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class AuthUser:
    """Stable application identity established by authentication."""

    user_id: str
    email: str
    display_name: str
    employee_id: str | None = None
    profile: dict[str, Any] | None = None
