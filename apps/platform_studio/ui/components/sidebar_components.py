import os
import streamlit as st


# ============================================================
# SVG IMAGE
# ============================================================

def render_svg_image(
    image_path,
    width=24
):

    if os.path.exists(image_path):

        st.image(
            image_path,
            width=width
        )


# ============================================================
# SIDEBAR NAV BUTTON
# ============================================================

def render_sidebar_nav_button(

    page_name,

    icon_path,

    is_selected
):

    button_type = (
        "primary"
        if is_selected
        else "secondary"
    )

    c1, c2 = st.sidebar.columns(
        [1, 5]
    )

    with c1:

        render_svg_image(
            icon_path,
            width=30
        )

    with c2:

        clicked = st.button(

            page_name,

            use_container_width=True,

            type=button_type,

            key=f"nav_{page_name}"
        )

    return clicked


# ============================================================
# QUICK ACTION ICON
# ============================================================

def render_quick_action(

    label,

    icon_path
):

    render_svg_image(
        icon_path,
        width=25
    )

    return st.button(

        label,

        use_container_width=True,

        key=f"quick_action_{label}"
    )
