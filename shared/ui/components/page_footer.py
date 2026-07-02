import streamlit as st

def render_page_footer():

    st.markdown(
        """
        <style>
        .page-footer {
            position: fixed;
            bottom: 0;
            z-index: 999;
            background-color: #b7a99a;
            border-top: 2px solid #000;
            padding: 12px 16px;
            margin-top: 1rem;
            width: calc(100% - 256px);
            left: 256px;
        }

        .footer-row {
            display: flex;
            width: 100%;
            align-items: center;
        }

        .footer-left,
        .footer-center,
        .footer-right {
            flex: 1;
            color: #000;
            font-size: 0.85rem;
        }

        .footer-left {
            text-align: left;
        }

        .footer-center {
            text-align: center;
        }

        .footer-right {
            text-align: right;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="page-footer">
            <div class="footer-row">
                <div class="footer-left">
                    US and Non-US Persons
                </div>
                <div class="footer-center">
                    Technical Data/Information <b>Strictly Prohibited</b>
                </div>
                <div class="footer-right">
                    US and Non-US Persons
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )