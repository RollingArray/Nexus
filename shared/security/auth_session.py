"""Authenticated session returned by the magic-link flow."""

from dataclasses import dataclass

from shared.security.auth_user import AuthUser


@dataclass(frozen=True, slots=True)
class AuthSession:
    access_token: str
    token_type: str
    user: AuthUser
