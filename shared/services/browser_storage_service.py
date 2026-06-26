"""
Browser Storage Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides browser local storage
access for DataLense.

This service hides the underlying
browser storage implementation
from the application.
"""

from streamlit_local_storage import (
    LocalStorage
)


# ============================================================
# BROWSER STORAGE
# ============================================================

class BrowserStorageService:

    # ========================================================
    # INITIALIZE
    # ========================================================

    def __init__(self):

        self._storage = (
            LocalStorage()
        )

    # ========================================================
    # USER
    # ========================================================

    USER_ID_KEY = (
        "datalense.user.id"
    )

    # ========================================================
    # GET USER ID
    # ========================================================

    def get_user_id(
        self
    ) -> str | None:

        return self._storage.getItem(
            self.USER_ID_KEY
        )

    # ========================================================
    # SET USER ID
    # ========================================================

    def set_user_id(
        self,
        user_id: str
    ):

        self._storage.setItem(

            self.USER_ID_KEY,

            user_id
        )

    # ========================================================
    # CLEAR USER ID
    # ========================================================

    def clear_user_id(
        self
    ):

        self._storage.deleteItem(
            self.USER_ID_KEY
        )