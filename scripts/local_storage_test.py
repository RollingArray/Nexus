"""
Local Storage Spike

Purpose
-------
Validate browser local storage
for future platform integration.
"""

import streamlit as st

from streamlit_local_storage import LocalStorage

from shared.config.constants import APP_NAME

storage = LocalStorage()

st.title("Browser Storage Test")

# ============================================================
# SAVE
# ============================================================

if st.button("Save"):

    storage.setItem(f"{APP_NAME}.test", f"Hello {APP_NAME}")

    st.success("Saved.")

# ============================================================
# LOAD
# ============================================================

if st.button("Load"):

    value = storage.getItem(f"{APP_NAME}.test")

    st.write(value)

# ============================================================
# DELETE
# ============================================================

if st.button("Delete"):

    storage.deleteItem(f"{APP_NAME}.test")

    st.success("Deleted.")
