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

import streamlit as st

from streamlit_local_storage import (
    LocalStorage
)

from shared.config.constants import USER_ID_KEY
from shared.services.safe_local_storage import SafeLocalStorage


# ============================================================
# BROWSER STORAGE
# ============================================================

class BrowserStorageService:

    # ========================================================
    # INITIALIZE
    # ========================================================

    def __init__(self):

        self._storage = (
            SafeLocalStorage()
        )
        
    # ========================================================
    # GET USER ID
    # ========================================================

    def get_user_id(
        self
    ) -> str | None:

        user_id = self._storage.getItem(
            USER_ID_KEY
        )

        return user_id

    # ========================================================
    # SET USER ID
    # ========================================================

    def set_user_id(
        self,
        user_id: str
    ):

        result = self._storage.setItem(

            USER_ID_KEY,

            user_id
        )

    # ========================================================
    # CLEAR USER ID
    # ========================================================

    def clear_user_id(
        self
    ):

        self._storage.deleteItem(
            USER_ID_KEY
        )