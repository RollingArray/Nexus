"""
Local Storage Spike

Purpose
-------
Validate browser local storage
for future DataLense integration.
"""

import streamlit as st

from streamlit_local_storage import (
    LocalStorage
)

storage = LocalStorage()

st.title(
    "Browser Storage Test"
)

# ============================================================
# SAVE
# ============================================================

if st.button(
    "Save"
):

    storage.setItem(

        "datalense.test",

        "Hello DataLense"
    )

    st.success(
        "Saved."
    )

# ============================================================
# LOAD
# ============================================================

if st.button(
    "Load"
):

    value = storage.getItem(
        "datalense.test"
    )

    st.write(value)

# ============================================================
# DELETE
# ============================================================

if st.button(
    "Delete"
):

    storage.deleteItem(
        "datalense.test"
    )

    st.success(
        "Deleted."
    )