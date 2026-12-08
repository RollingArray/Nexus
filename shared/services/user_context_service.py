"""Resolve application identity exclusively from a verified JWT."""

from shared.security.auth_session import AuthSession
from shared.security.authenticated_user_repository import AuthenticatedUserRepository
from shared.security.authentication_provider import get_token_service
from shared.services.session_service import SessionService


class UserContextService:
    def __init__(self, session_service=None):
        self._repository = AuthenticatedUserRepository()
        self._session_service = (
            session_service
            if session_service is not None
            else SessionService()
        )
        self._token_service = None

    def _get_token_service(self):
        if self._token_service is None:
            self._token_service = get_token_service()
        return self._token_service

    def initialize_browser_session(self):
        """Load browser cookie state before processing authentication."""
        initialize = getattr(
            self._session_service,
            "initialize_browser_cookie",
            None,
        )
        if initialize is not None:
            initialize()

    def start_authenticated_session(self, auth_session: AuthSession):
        if auth_session is None:
            raise ValueError("An authenticated session is required.")

        identity = self._get_token_service().validate_access_token(
            auth_session.access_token
        )

        if (
            identity.user_id != auth_session.user.user_id
            or identity.email.strip().lower()
            != auth_session.user.email.strip().lower()
        ):
            raise ValueError("The authenticated identity does not match its token.")

        user = self._repository.find_by_user_id(identity.user_id)

        if user is None:
            raise ValueError("The authenticated user no longer exists.")

        if user.email.strip().lower() != identity.email.strip().lower():
            raise ValueError("The authenticated user record does not match.")

        self._session_service.start_session(
            user_id=user.user_id,
            access_token=auth_session.access_token,
        )
        return user

    def get_current_user(self):
        return self.resolve_current_user()

    def resolve_current_user(self):
        session = self._session_service.get_current_session()
        access_token = self._session_service.get_access_token()

        # After a browser refresh, Streamlit session state is empty.
        # Recover the JWT from the browser cookie in that case.
        if not access_token:
            get_persistent_token = getattr(
                self._session_service,
                "get_persistent_access_token",
                None,
            )
            if get_persistent_token is not None:
                access_token = get_persistent_token()

        if not access_token:
            clear_state = getattr(
                self._session_service,
                "clear_session_state",
                self._session_service.end_session,
            )
            clear_state()
            return None

        try:
            identity = self._get_token_service().validate_access_token(
                access_token
            )

            if session is not None and identity.user_id != session.user_id:
                raise ValueError("Session identity mismatch.")

            user = self._repository.find_by_user_id(identity.user_id)

            if user is None:
                raise ValueError("Authenticated user was not found.")

            if user.email.strip().lower() != identity.email.strip().lower():
                raise ValueError("Authenticated email does not match.")

            if session is None:
                # Only restore after successful JWT and repository validation.
                self._session_service.restore_session(
                    user_id=user.user_id,
                    access_token=access_token,
                )
            else:
                self._session_service.update_last_activity()

            return user

        except Exception:
            self._session_service.end_session()
            return None

    def end_session(self):
        self._session_service.end_session()
