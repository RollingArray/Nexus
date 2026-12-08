"""Manage the browser-persisted authentication JWT.

The cookie is JavaScript-managed and is not HttpOnly.
Use only as the initial Streamlit session-persistence mechanism.
"""

import os
from datetime import datetime, timedelta, timezone

import extra_streamlit_components as stx
import streamlit as st

from shared.config.constants import APP_KEY
from shared.security.authentication_settings import AuthenticationSettings


class BrowserSessionCookie:
    """Read, write and delete the browser authentication cookie."""

    COOKIE_NAME = f"{APP_KEY}_session"
    MANAGER_KEY = f"_{APP_KEY}_cookie_manager"

    def __init__(
        self,
        manager=None,
        expiration_minutes=None,
        secure=None,
    ):
        # Do not instantiate CookieManager here. Its browser communication
        # can trigger a Streamlit rerun while a magic link is being verified.
        self._manager = manager
        self._loaded = False

        settings = AuthenticationSettings.load()
        self._expiration_minutes = (
            expiration_minutes
            if expiration_minutes is not None
            else settings.token_expiration_minutes
        )

        if secure is None:
            secure = os.environ.get(
                "AUTH_COOKIE_SECURE", "false"
            ).strip().lower() in {"1", "true", "yes"}

        self._secure = bool(secure)

    def _get_manager(self):
        """Create or retrieve the browser component only when needed."""
        if self._manager is not None:
            return self._manager

        existing = st.session_state.get(self.MANAGER_KEY)
        if existing is not None:
            self._manager = existing
        else:
            self._manager = stx.CookieManager(
                key=f"{APP_KEY}_cookie_manager"
            )
            st.session_state[self.MANAGER_KEY] = self._manager

        return self._manager

    def load(self):
        """Refresh cookies from the browser for this Streamlit run."""
        self._get_manager().get_all(
            key=f"{APP_KEY}_auth_cookie_read"
        )
        self._loaded = True

    def get_token(self):
        """Return the persisted JWT, if present."""
        if not self._loaded:
            self.load()

        return self._get_manager().get(self.COOKIE_NAME)

    def set_token(self, token: str):
        """Persist the signed JWT until its configured expiry."""
        if not isinstance(token, str) or not token.strip():
            raise ValueError("A valid access token is required.")

        expires_at = datetime.now(timezone.utc) + timedelta(
            minutes=self._expiration_minutes
        )

        self._get_manager().set(
            self.COOKIE_NAME,
            token,
            key=f"{APP_KEY}_auth_cookie_set",
            path="/",
            expires_at=expires_at,
            secure=self._secure,
            same_site="lax",
        )

    def delete_token(self):
        """Expire the authentication cookie using its original component key."""
        self._get_manager().set(
            self.COOKIE_NAME,
            "",
            key=f"{APP_KEY}_auth_cookie_set",
            path="/",
            expires_at=datetime(1970, 1, 1, tzinfo=timezone.utc),
            secure=self._secure,
            same_site="lax",
        )
