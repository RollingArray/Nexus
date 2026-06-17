"""
Dialog Service

Author:
-------
Ranjoy Sen

Purpose:
--------
Centralized dialog state management.

Responsibilities:
-----------------
-
"""

import streamlit as st


# ============================================================
# OPEN DIALOG
# ============================================================

def open_dialog(
    dialog_name,
    payload=None
):

    st.session_state[
        "active_dialog"
    ] = dialog_name

    st.session_state[
        "dialog_payload"
    ] = payload


# ============================================================
# CLOSE DIALOG
# ============================================================

def close_dialog():

    st.session_state.pop(
        "active_dialog",
        None
    )

    st.session_state.pop(
        "dialog_payload",
        None
    )


# ============================================================
# GET ACTIVE DIALOG
# ============================================================

def get_active_dialog():

    return st.session_state.get(
        "active_dialog"
    )


# ============================================================
# GET PAYLOAD
# ============================================================

def get_dialog_payload():

    return st.session_state.get(
        "dialog_payload"
    )