"""
User Session Card

Author:
-------
Ranjoy Sen

Purpose:
--------
Collects user information
required to start a
DataLense session.
"""

import streamlit as st

from shared.domain.models.user_context_model import (
    UserContextModel
)

# ============================================================
# USER SESSION CARD
# ============================================================

def render_user_session_card():

    with st.container(border=True):

        st.subheader(
            "Welcome"
        )

        st.caption(
            (
                "Enter your details to "
                "start a DataLense session."
            )
        )

        email = st.text_input(

            label=
                "Email address",

            placeholder=
                "firstname.lastname@domain.com"
        )

        submitted = st.button(

            "Start Session",

            use_container_width=True,

            type="primary"
        )

    if not submitted:

        return None

    if not email.strip():

        st.warning(
            "Display Name is required."
        )

        return None

    return UserContextModel(

        email=
            email.strip()
    )