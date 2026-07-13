"""
Prediction State

Author:
-------
Ranjoy Sen

Purpose:
--------
Maintains Prediction Studio
session state.

Responsibilities:
-----------------
- Initialize prediction state
- Store prediction results
- Manage selected model
- Persist workflow state
"""

import streamlit as st

# ============================================================
# PREDICTION RESULTS
# ============================================================

PREDICTION_RESULTS_KEY = "prediction_results"

# ============================================================
# PREDICTION FILTERS
# ============================================================

PREDICTION_FILTERS_KEY = "prediction_filters"


# ============================================================
# SAVE PREDICTION RESULTS
# ============================================================


def save_prediction_results(data):

    st.session_state[PREDICTION_RESULTS_KEY] = data


# ============================================================
# GET PREDICTION RESULTS
# ============================================================


def get_prediction_results():

    return st.session_state.get(PREDICTION_RESULTS_KEY)


# ============================================================
# CLEAR PREDICTION RESULTS
# ============================================================


def clear_prediction_results():

    if PREDICTION_RESULTS_KEY in st.session_state:

        del st.session_state[PREDICTION_RESULTS_KEY]


# ============================================================
# CHECK RESULTS EXIST
# ============================================================


def has_prediction_results():

    return PREDICTION_RESULTS_KEY in st.session_state


# ============================================================
# SAVE FILTER STATE
# ============================================================


def save_prediction_filters(filters):

    st.session_state[PREDICTION_FILTERS_KEY] = filters


# ============================================================
# GET FILTER STATE
# ============================================================


def get_prediction_filters():

    return st.session_state.get(PREDICTION_FILTERS_KEY, {})


# ============================================================
# CLEAR FILTER STATE
# ============================================================


def clear_prediction_filters():

    if PREDICTION_FILTERS_KEY in st.session_state:

        del st.session_state[PREDICTION_FILTERS_KEY]


# ============================================================
# CLEAR ALL PREDICTION STATE
# ============================================================


def clear_prediction_state():

    clear_prediction_results()

    clear_prediction_filters()
