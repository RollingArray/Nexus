import streamlit as st


# ============================================================
# GUIDELINE
# ============================================================

def render_guideline(

    title,

    items,

    icon="ℹ️",

    variant="info"
):

    # ========================================================
    # COLORS
    # ========================================================

    styles = {

        "info": {
            "bg": "#1F2937",
            "border": "#3B82F6",
            "title": "#DBEAFE"
        },

        "success": {
            "bg": "#052E16",
            "border": "#22C55E",
            "title": "#DCFCE7"
        },

        "warning": {
            "bg": "#451A03",
            "border": "#F59E0B",
            "title": "#FEF3C7"
        },

        "error": {
            "bg": "#450A0A",
            "border": "#EF4444",
            "title": "#FECACA"
        }
    }

    style = styles.get(
        variant,
        styles["info"]
    )

    # ========================================================
    # STYLES
    # ========================================================

    st.markdown(
        f"""
        <style>

        .dl-guideline-container {{

            background-color: {style['bg']};

            border-left: 4px solid {style['border']};

            border-radius: 6px;

            padding: 0.85rem;

            margin-bottom: 1rem;
        }}

        .dl-guideline-title {{

            color: {style['title']};

            font-size: 0.95rem;

            font-weight: 700;

            margin-bottom: 0.5rem;
        }}

        .dl-guideline-item {{

            color: #D1D5DB;

            font-size: 0.9rem;

            margin-bottom: 0.25rem;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

    # ========================================================
    # BUILD LIST
    # ========================================================

    content = ""

    for item in items:

        content += (
            f"<div class='dl-guideline-item'>"
            f"• {item}"
            f"</div>"
        )

    # ========================================================
    # RENDER
    # ========================================================

    st.markdown(

        f"<div class='dl-guideline-container'>"

        f"<div class='dl-guideline-title'>"
        f"{icon} {title}"
        f"</div>"

        f"{content}"

        f"</div>",

        unsafe_allow_html=True
    )