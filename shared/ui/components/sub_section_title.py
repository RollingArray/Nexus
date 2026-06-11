import streamlit as st


# ============================================================
# SUBSECTION TITLE
# ============================================================

def render_subsection_title(

    title,

    description=None
):

    st.markdown(
        """
        <style>

        .dl-subsection-title {

            font-size: 1rem;

            font-weight: 600;

            color: #60A5FA;

            margin-top: 0.5rem;

            margin-bottom: 0.2rem;
        }

        .dl-subsection-description {

            font-size: 0.85rem;

            color: #9CA3AF;

            margin-bottom: 0.75rem;

            border-bottom: 1px solid #374151;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown(

        f"<div class='dl-subsection-title'>"
        f"➤ {title}"
        f"</div>",

        unsafe_allow_html=True
    )

    if description:

        st.markdown(

            f"<div class='dl-subsection-description'>"
            f"{description}"
            f"</div>",

            unsafe_allow_html=True
        )

    st.caption("")