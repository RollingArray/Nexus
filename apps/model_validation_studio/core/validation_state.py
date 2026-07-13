"""
Validation State

Author:
-------
Ranjoy Sen

Purpose:
--------
Maintains Validation Studio
session state.

Responsibilities:
-----------------
- Store uploaded datasets
- Store validation results
- Maintain workflow state
"""

import streamlit as st

# ============================================================
# SAVE VALIDATION STATE
# ============================================================


def save_validation_state(data):
    """
    Stores validation results in Streamlit session state.
    """

    st.session_state["validation_results"] = data


# ============================================================
# GET VALIDATION STATE
# ============================================================


def get_validation_state():
    """
    Retrieves validation state.
    """

    return st.session_state.get("validation_results")


# ============================================================
# CLEAR VALIDATION STATE
# ============================================================


def clear_validation_state():
    """
    Clears validation state.
    """

    if "validation_results" in st.session_state:
        del st.session_state["validation_results"]


# ============================================================
# CHECK STATE EXISTS
# ============================================================


def has_validation_state():

    return "validation_results" in st.session_state
