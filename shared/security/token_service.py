"""JWT creation and validation compatible with FORGE authentication."""

import os
from datetime import datetime, timedelta, timezone

import jwt
from jwt import InvalidTokenError

from shared.security.auth_user import AuthUser
from shared.security.authentication_settings import AuthenticationSettings


class TokenService:
    """Create and validate signed application access tokens."""

    def __init__(
        self,
        settings: AuthenticationSettings | None = None,
        secret: str | None = None,
    ) -> None:
        self._settings = settings or AuthenticationSettings.load()
        self._secret = (
            secret if secret is not None
            else os.environ.get("AUTH_JWT_SECRET", "")
        )

        if not self._secret:
            raise RuntimeError(
                "AUTH_JWT_SECRET must be configured before authentication."
            )

        if len(self._secret.encode("utf-8")) < 32:
            raise ValueError(
                "AUTH_JWT_SECRET must contain at least 32 bytes."
            )

    def create_access_token(self, user: AuthUser) -> str:
        """Create a signed JWT containing the authenticated identity."""

        now = datetime.now(timezone.utc)
        expires_at = now + timedelta(
            minutes=self._settings.token_expiration_minutes
        )

        payload = {
            "sub": user.user_id,
            "email": user.email,
            "display_name": user.display_name,
            "iat": now,
            "exp": expires_at,
        }

        return jwt.encode(
            payload,
            self._secret,
            algorithm=self._settings.token_algorithm,
        )

    def validate_access_token(self, token: str) -> AuthUser:
        """Validate a JWT and reconstruct its authenticated identity."""

        if not isinstance(token, str) or not token.strip():
            raise ValueError("Access token is required.")

        try:
            payload = jwt.decode(
                token,
                self._secret,
                algorithms=[self._settings.token_algorithm],
                options={
                    "require": [
                        "sub",
                        "email",
                        "display_name",
                        "iat",
                        "exp",
                    ]
                },
            )
        except InvalidTokenError as error:
            raise ValueError("Invalid or expired access token.") from error

        user_id = payload.get("sub")
        email = payload.get("email")
        display_name = payload.get("display_name")

        if not all(
            isinstance(value, str) and value.strip()
            for value in (user_id, email, display_name)
        ):
            raise ValueError("Access token contains an invalid identity.")

        return AuthUser(
            user_id=user_id,
            email=email,
            display_name=display_name,
        )
