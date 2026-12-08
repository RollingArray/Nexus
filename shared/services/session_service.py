"""Manage authenticated Streamlit application sessions."""

from datetime import datetime
import uuid

import streamlit as st

from shared.domain.models.session_model import SessionModel
from shared.security.browser_session_cookie import BrowserSessionCookie


class SessionService:
    CURRENT_USER_KEY = "current_user"
    CURRENT_SESSION_KEY = "current_session"
    ACCESS_TOKEN_KEY = "auth_access_token"

    def __init__(self, cookie_service=None):
        self._cookie_service = (
            cookie_service
            if cookie_service is not None
            else BrowserSessionCookie()
        )

    def initialize_browser_cookie(self):
        """Initialise or refresh browser cookie state for this run."""
        self._cookie_service.load()

    def start_session(self, user_id: str, access_token: str) -> SessionModel:
        """Start a verified session and persist its JWT in the browser."""
        if not user_id or not access_token:
            raise ValueError("A verified user and access token are required.")

        session = self._create_session(user_id)

        st.session_state[self.CURRENT_SESSION_KEY] = session
        st.session_state[self.ACCESS_TOKEN_KEY] = access_token

        self._cookie_service.set_token(access_token)
        return session

    def restore_session(
        self, user_id: str, access_token: str
    ) -> SessionModel:
        """Restore in-memory session state after JWT validation.

        This method deliberately does not issue or refresh a cookie.
        """
        if not user_id or not access_token:
            raise ValueError("A verified user and access token are required.")

        session = self._create_session(user_id)

        st.session_state[self.CURRENT_SESSION_KEY] = session
        st.session_state[self.ACCESS_TOKEN_KEY] = access_token
        return session

    @staticmethod
    def _create_session(user_id: str) -> SessionModel:
        now = datetime.now()
        return SessionModel(
            session_id=f"SES_{uuid.uuid4()}",
            user_id=user_id,
            started_on=now,
            last_activity_on=now,
        )

    def get_current_session(self) -> SessionModel | None:
        return st.session_state.get(self.CURRENT_SESSION_KEY)

    def get_access_token(self) -> str | None:
        """Return the token cached in the current Streamlit session."""
        return st.session_state.get(self.ACCESS_TOKEN_KEY)

    def get_persistent_access_token(self) -> str | None:
        """Read the JWT from the browser cookie."""
        return self._cookie_service.get_token()

    def has_session(self) -> bool:
        return bool(
            self.get_current_session()
            and self.get_access_token()
        )

    def clear_session_state(self) -> None:
        """Clear only in-memory session state."""
        st.session_state.pop(self.CURRENT_SESSION_KEY, None)
        st.session_state.pop(self.ACCESS_TOKEN_KEY, None)
        st.session_state.pop(self.CURRENT_USER_KEY, None)

    def end_session(self) -> None:
        """Sign out by clearing state and deleting the browser cookie."""
        self.clear_session_state()
        self._cookie_service.delete_token()

    def update_last_activity(self) -> None:
        session = self.get_current_session()
        if session is not None:
            session.last_activity_on = datetime.now()
