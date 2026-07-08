"""
Safe Local Storage

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides a resilient wrapper around
Streamlit Local Storage.

Responsibilities:
-----------------
- Safely access browser local storage
- Handle uninitialized storage state
- Prevent first-load browser errors
- Abstract third-party storage behavior
"""

from streamlit_local_storage import LocalStorage

class SafeLocalStorage(
    LocalStorage
):

    def getItem(
        self,
        key
    ):

        if self.storedItems is None:

            self.storedItems = {}

        return super().getItem(key)