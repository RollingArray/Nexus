import streamlit as st


# ============================================================
# TRAINING RESULTS
# ============================================================

def get_training_results():

    return st.session_state.get(
        "training_results"
    )


# ============================================================
# SET RESULTS
# ============================================================

def set_training_results(
    results
):

    st.session_state[
        "training_results"
    ] = results


# ============================================================
# CLEAR RESULTS
# ============================================================

def clear_training_results():

    st.session_state.pop(
        "training_results",
        None
    )