"""Collect an email address to request a passwordless sign-in link."""

import streamlit as st


def render_user_session_card():
    """Render the minimal email form inside the parent login panel."""

    with st.form("magic_link_request_form", border=False, enter_to_submit=False):
        email = st.text_input(
            "Corporate email address",
            placeholder="firstname.lastname@collins.com",
        )
        submitted = st.form_submit_button(
            "Send secure sign-in link",
            use_container_width=True,
            type="primary",
        )

    if not submitted:
        return None

    normalized_email = email.strip().lower()

    if normalized_email.count("@") != 1:
        st.warning("Please enter a valid email address.")
        return None

    return normalized_email
