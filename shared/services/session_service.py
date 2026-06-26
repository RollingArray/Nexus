"""
Session Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Manages the current DataLense
application session.
"""

from datetime import datetime
import uuid

import streamlit as st

from shared.domain.models.session_model import (
    SessionModel
)


# ============================================================
# SESSION SERVICE
# ============================================================

class SessionService:

    CURRENT_USER_KEY = (
        "current_user"
    )

    CURRENT_SESSION_KEY = (
        "current_session"
    )

    # ========================================================
    # START SESSION
    # ========================================================

    def start_session(
        self,
        user_id: str
    ) -> SessionModel:

        if self.has_session():

            return self.get_current_session()
    
        session = SessionModel(

            session_id=
                f"SES_{uuid.uuid4()}",

            user_id=
                user_id,

            started_on=
                datetime.now(),

            last_activity_on=
                datetime.now()
        )

        st.session_state[
            self.CURRENT_SESSION_KEY
        ] = session

        return session

    # ========================================================
    # CURRENT SESSION
    # ========================================================

    def get_current_session(
        self
    ) -> SessionModel | None:

        return st.session_state.get(
            self.CURRENT_SESSION_KEY
        )

    # ========================================================
    # HAS SESSION
    # ========================================================

    def has_session(
        self
    ) -> bool:

        return (
            self.CURRENT_SESSION_KEY
            in st.session_state
        )

    # ========================================================
    # END SESSION
    # ========================================================

    def end_session(
        self
    ):

        st.session_state.pop(
            self.CURRENT_SESSION_KEY,
            None
        )

    # ========================================================
    # UPDATE ACTIVITY
    # ========================================================

    def update_last_activity(
        self
    ):

        session = (
            self.get_current_session()
        )

        if session:

            self._session_service.update_last_activity()

            return (
                self._repository.find_by_user_id(
                    session.user_id
                )
            )