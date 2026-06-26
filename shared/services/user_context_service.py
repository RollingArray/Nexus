"""
User Context Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides the current DataLense
user context.

Responsible for restoring,
creating and clearing the
current user.
"""

from datetime import datetime
import uuid

from shared.services.browser_storage_service import (
    BrowserStorageService
)

from shared.domain.models.user_model import (
    UserModel
)

from shared.domain.models.user_context_model import (
    UserContextModel
)

from shared.services.session_service import (
    SessionService
)

from shared.services.user_repository import (
    UserRepository
)


# ============================================================
# USER CONTEXT SERVICE
# ============================================================

class UserContextService:

    def __init__(self):

        self._repository = (
            UserRepository()
        )

        self._session_service = (
            SessionService()
        )

        self._browser_storage = (
            BrowserStorageService()
        )

    # ========================================================
    # CURRENT USER
    # ========================================================

    def get_current_user(
        self
    ) -> UserModel | None:

        session = (
            self._session_service
            .get_current_session()
        )

        if session is None:

            return None

        return (
            self._repository
            .find_by_user_id(
                session.user_id
            )
        )

    # ============================================================
    # START SESSION
    # ============================================================

    def start_session(
        self,
        request: UserContextModel
    ) -> UserModel:

        user = (
            self._repository.find_by_email(
                request.email
            )
        )

        if user is None:

            user = UserModel(

                user_id=
                    f"USR_{uuid.uuid4()}",

                email=
                    request.email.lower(),

                display_name=
                    self._build_display_name(
                        request.email
                    ),

                created_on=
                    datetime.now(),

                last_login=
                    datetime.now()
            )

            self._repository.add(
                user
            )

        else:

            user.last_login = (
                datetime.now()
            )

            self._repository.update(
                user
            )

        self._browser_storage.set_user_id(
            user.user_id
        )

        self._session_service.start_session(
            user.user_id
        )

        return user
    
    # ========================================================
    # RESOLVE CURRENT USER
    # ========================================================

    def resolve_current_user(
        self
    ) -> UserModel | None:

        # ====================================================
        # EXISTING SESSION
        # ====================================================

        session = (
            self._session_service
            .get_current_session()
        )

        if session:

            return (
                self._repository.find_by_user_id(
                    session.user_id
                )
            )

        # ====================================================
        # BROWSER STORAGE
        # ====================================================

        user_id = (
            self._browser_storage
            .get_user_id()
        )

        if not user_id:

            return None

        # ====================================================
        # LOAD USER
        # ====================================================

        user = (
            self._repository.find_by_user_id(
                user_id
            )
        )

        if user is None:

            self._browser_storage.clear_user_id()

            return None

        # ====================================================
        # NEW APPLICATION SESSION
        # ====================================================

        self._session_service.start_session(
            user.user_id
        )

        return user
    
    # ============================================================
    # END SESSION
    # ============================================================

    def end_session(
        self
    ):

        self._session_service.end_session()

        self._browser_storage.clear_user_id()
    
    # ========================================================
    # BUILD DISPLAY NAME
    # ========================================================

    def _build_display_name(
        self,
        email: str
    ) -> str:

        local_part = (
            email
            .split("@")[0]
        )

        return (
            local_part
            .replace(".", " ")
            .replace("_", " ")
            .title()
        )