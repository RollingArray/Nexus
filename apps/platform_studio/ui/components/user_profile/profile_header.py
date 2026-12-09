"""
Profile Header
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Renders the identity header for the authenticated user's profile.

Responsibilities:
-----------------
- Display the user's identity information
- Render the profile header
"""

from html import escape

import streamlit as st


def render_profile_header(display_name: str, email: str) -> None:
    """Render the user's profile summary."""
    name = display_name or email or "User"

    initials = "".join(
        part[0].upper()
        for part in name.split()
        if part
    )[:2] or "U"

    safe_name = escape(name)
    safe_initials = escape(initials)
    safe_email = escape(email or "")

    st.markdown(
        f"""
        <div style="
            display:flex;
            align-items:center;
            gap:16px;
            padding:16px 0 22px 0;
        ">
            <div style="
                width:56px;
                height:56px;
                min-width:56px;
                border-radius:50%;
                display:flex;
                align-items:center;
                justify-content:center;
                background:var(--primary-color);
                color:white;
                font-size:20px;
                font-weight:600;
            ">{safe_initials}</div>
            <div>
                <div style="font-size:20px;font-weight:600;">
                    {safe_name}
                </div>
                <div style="color:var(--text-color);opacity:.7;">
                    {safe_email}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
