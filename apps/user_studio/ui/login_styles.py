"""
Login Styles
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Defines the background artwork and visual styling for the passwordless login page.

Responsibilities:
-----------------
- Provide the login page background artwork
- Apply login page CSS and responsive styling
"""

import streamlit as st

from shared.config.constants import APP_KEY


def render_login_styles():
    """Apply the login page background and visual styles."""

    background_uri = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxODAwIiBoZWlnaHQ9IjExMDAiIHZpZXdCb3g9IjAgMCAxODAwIDExMDAiIGZpbGw9Im5vbmUiPgo8ZGVmcz4KICA8bGluZWFyR3JhZGllbnQgaWQ9IndhdmVBIiB4MT0iMCIgeTE9IjAiIHgyPSIxNjAwIiB5Mj0iODAwIiBncmFkaWVudFVuaXRzPSJ1c2VyU3BhY2VPblVzZSI+CiAgICA8c3RvcCBzdG9wLWNvbG9yPSIjMTY0NkE4IiBzdG9wLW9wYWNpdHk9IjAiLz4KICAgIDxzdG9wIG9mZnNldD0iLjQ4IiBzdG9wLWNvbG9yPSIjMDg3OUU4IiBzdG9wLW9wYWNpdHk9Ii40OCIvPgogICAgPHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjMTZDOUY0IiBzdG9wLW9wYWNpdHk9Ii43NiIvPgogIDwvbGluZWFyR3JhZGllbnQ+CiAgPGxpbmVhckdyYWRpZW50IGlkPSJ3YXZlQiIgeDE9IjEwMCIgeTE9IjkwMCIgeDI9IjE3MDAiIHkyPSI1MDAiIGdyYWRpZW50VW5pdHM9InVzZXJTcGFjZU9uVXNlIj4KICAgIDxzdG9wIHN0b3AtY29sb3I9IiMzNDM2QzkiIHN0b3Atb3BhY2l0eT0iLjA1Ii8+CiAgICA8c3RvcCBvZmZzZXQ9Ii41MiIgc3RvcC1jb2xvcj0iIzE3NkRGRiIgc3RvcC1vcGFjaXR5PSIuNTIiLz4KICAgIDxzdG9wIG9mZnNldD0iMSIgc3RvcC1jb2xvcj0iIzIzRDVGNCIgc3RvcC1vcGFjaXR5PSIuNyIvPgogIDwvbGluZWFyR3JhZGllbnQ+CiAgPGxpbmVhckdyYWRpZW50IGlkPSJ3YXZlQyIgeDE9IjAiIHkxPSIxMDAwIiB4Mj0iMTcwMCIgeTI9IjY1MCIgZ3JhZGllbnRVbml0cz0idXNlclNwYWNlT25Vc2UiPgogICAgPHN0b3Agc3RvcC1jb2xvcj0iIzI3MzlBOSIgc3RvcC1vcGFjaXR5PSIuMDgiLz4KICAgIDxzdG9wIG9mZnNldD0iLjU1IiBzdG9wLWNvbG9yPSIjMDg2OUQ5IiBzdG9wLW9wYWNpdHk9Ii4zNSIvPgogICAgPHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjMTNCRkVBIiBzdG9wLW9wYWNpdHk9Ii41OCIvPgogIDwvbGluZWFyR3JhZGllbnQ+CiAgPHJhZGlhbEdyYWRpZW50IGlkPSJnbG93IiBjeD0iMCIgY3k9IjAiIHI9IjEiIGdyYWRpZW50VHJhbnNmb3JtPSJtYXRyaXgoNzAwIDAgMCA0NzAgMTQ1MCA4NTApIiBncmFkaWVudFVuaXRzPSJ1c2VyU3BhY2VPblVzZSI+CiAgICA8c3RvcCBzdG9wLWNvbG9yPSIjMDc1OEQ3IiBzdG9wLW9wYWNpdHk9Ii4yNCIvPgogICAgPHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjMDc1OEQ3IiBzdG9wLW9wYWNpdHk9IjAiLz4KICA8L3JhZGlhbEdyYWRpZW50PgogIDxwYXR0ZXJuIGlkPSJkb3RzIiB3aWR0aD0iMjIiIGhlaWdodD0iMjIiIHBhdHRlcm5Vbml0cz0idXNlclNwYWNlT25Vc2UiPgogICAgPGNpcmNsZSBjeD0iMiIgY3k9IjIiIHI9IjEuNSIgZmlsbD0iIzYxRERGRSIgZmlsbC1vcGFjaXR5PSIuNjUiLz4KICA8L3BhdHRlcm4+CiAgPGZpbHRlciBpZD0ic29mdCIgeD0iLTMwJSIgeT0iLTUwJSIgd2lkdGg9IjE2MCUiIGhlaWdodD0iMjAwJSI+CiAgICA8ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSIxNiIvPgogIDwvZmlsdGVyPgogIDxjbGlwUGF0aCBpZD0ibG93ZXIiPgogICAgPHBhdGggZD0iTTAgNjAwSDE4MDBWMTEwMEgweiIvPgogIDwvY2xpcFBhdGg+CjwvZGVmcz4KCjxlbGxpcHNlIGN4PSIxNDUwIiBjeT0iODUwIiByeD0iNzAwIiByeT0iNDcwIiBmaWxsPSJ1cmwoI2dsb3cpIi8+Cgo8ZyBjbGlwLXBhdGg9InVybCgjbG93ZXIpIj4KICA8cGF0aCBkPSJNLTEwMCA5MDBDMjMwIDY0MCA0MjAgMTA0MCA3NzAgODUwUzEyODAgNTIwIDE1NzAgNzEwczM5MCA3MCA1MDAtNDB2NTIwSC0xMDB6IgogICAgICAgIGZpbGw9InVybCgjd2F2ZUEpIiBvcGFjaXR5PSIuNTgiLz4KICA8cGF0aCBkPSJNLTEwMCAxMDEwQzIyMCA3NjAgNDIwIDEwNTAgNzcwIDkzMHM1NjAtNDMwIDg1MC0yNTAgNDIwIDEwMCA1NTAtMjAiCiAgICAgICAgc3Ryb2tlPSJ1cmwoI3dhdmVCKSIgc3Ryb2tlLXdpZHRoPSIxMTAiIG9wYWNpdHk9Ii40MiIgZmlsdGVyPSJ1cmwoI3NvZnQpIi8+CiAgPHBhdGggZD0iTS0xMDAgOTcwQzIzMCA3MTAgNDMwIDEwNTAgNzgwIDkwMHM1NTAtNDIwIDg1MC0yMzAgNDIwIDkwIDU1MC0zNSIKICAgICAgICBzdHJva2U9InVybCgjd2F2ZUIpIiBzdHJva2Utd2lkdGg9IjMiLz4KICA8cGF0aCBkPSJNLTEwMCAxMDUwQzI1MCA4MjAgNDcwIDExMTAgODIwIDk2MHM1MjAtMzUwIDgwMC0yMDAgNDMwIDkwIDU2MC00MCIKICAgICAgICBzdHJva2U9InVybCgjd2F2ZUMpIiBzdHJva2Utd2lkdGg9IjIiLz4KICA8cGF0aCBkPSJNLTEwMCAxMDgwQzI2MCA4NTAgNDgwIDExMjAgODIwIDEwMDBzNTQwLTM0MCA4MTAtMTgwIDQyMCA4MCA1NTAtNDAiCiAgICAgICAgc3Ryb2tlPSIjMTlCREYyIiBzdHJva2Utb3BhY2l0eT0iLjUiIHN0cm9rZS13aWR0aD0iMiIvPgogIDxwYXRoIGQ9Ik0tMTAwIDkzMEMyMzAgNzAwIDQzMCAxMDUwIDc3MCA4ODBzNTUwLTM5MCA4NTAtMjEwIDQzMCA4MCA1NjAtNTAiCiAgICAgICAgc3Ryb2tlPSJ1cmwoI2RvdHMpIiBzdHJva2Utd2lkdGg9IjE4MCIgb3BhY2l0eT0iLjUyIi8+CiAgPHBhdGggZD0iTS0xMDAgMTAxMEMyNTAgNzkwIDQ3MCAxMDkwIDgyMCA5NDBzNTMwLTM1MCA4MTAtMTkwIDQyMCA5MCA1NTAtMzUiCiAgICAgICAgc3Ryb2tlPSIjNDZDRkZCIiBzdHJva2Utb3BhY2l0eT0iLjMyIiBzdHJva2Utd2lkdGg9IjEuNSIgc3Ryb2tlLWRhc2hhcnJheT0iMyA5Ii8+CiAgPGcgZmlsbD0iIzc1RTZGRiI+CiAgICA8Y2lyY2xlIGN4PSI3MjAiIGN5PSI5NDQiIHI9IjQiLz4KICAgIDxjaXJjbGUgY3g9IjEwMjAiIGN5PSI4MTUiIHI9IjQiLz4KICAgIDxjaXJjbGUgY3g9IjEyNjAiIGN5PSI3MTYiIHI9IjQiLz4KICAgIDxjaXJjbGUgY3g9IjE1MDAiIGN5PSI3NjAiIHI9IjQiLz4KICAgIDxjaXJjbGUgY3g9IjE2NjAiIGN5PSI4MzAiIHI9IjMiLz4KICA8L2c+CjwvZz4KPC9zdmc+"

    st.markdown(
            f"""
            <style>
            [data-testid="stAppViewContainer"] {{
                background-color: #050A17;
                background-image:
                    linear-gradient(
                        180deg,
                        rgba(5, 10, 23, 0.82) 0%,
                        rgba(5, 10, 23, 0.68) 55%,
                        rgba(5, 10, 23, 0.48) 100%
                    ),
                    url("{background_uri}");
                background-size: cover, cover;
                background-position: center, center;
                background-repeat: no-repeat;
                background-attachment: fixed;
                color: #EDF3FF;
            }}

            [data-testid="stHeader"] {{
                background: transparent;
            }}

            [data-testid="stMain"] {{
                background: transparent;
            }}


            [data-testid="stHorizontalBlock"] {{
                align-items: stretch;
            }}

            [data-testid="InputInstructions"] {{
                display: none !important;
            }}

            .main .block-container {{
                max-width: 1320px;
                padding: 3.5rem 2rem 1.5rem;
            }}

            /* Equal-height translucent panels */


            .st-key-{APP_KEY}-auth-card {{
                min-height: 620px;
                height: 100%;
                box-sizing: border-box;
                border-radius: 24px;
                padding: 2.7rem;
                overflow: visible;
                display: flex;
                flex-direction: column;
                backdrop-filter: blur(18px);
                -webkit-backdrop-filter: blur(18px);
            }}

            /* No old hero gradient: the page artwork is the visual backdrop. */

            .st-key-{APP_KEY}-auth-card {{
                background: rgba(10, 20, 42, 0.88);
                border: 1px solid rgba(91, 143, 220, 0.48);
                box-shadow:
                    0 22px 70px rgba(0, 0, 0, 0.38),
                    inset 0 1px 0 rgba(180, 220, 255, 0.08);
            }}

            .app-overline {{
                color: #A9A5FF;
                font-size: 0.72rem;
                font-weight: 750;
                letter-spacing: 0.19em;
                text-transform: uppercase;
                margin-top: 2.2rem;
            }}

            .app-hero-title {{
                color: #F5F8FF;
                font-size: clamp(2.25rem, 3.4vw, 3.25rem);
                font-weight: 760;
                letter-spacing: -0.055em;
                line-height: 1.12;
                max-width: 550px;
                margin: 1.2rem 0 1rem;
            }}

            .app-hero-description {{
                color: #B7C7E1;
                font-size: 0.98rem;
                line-height: 1.8;
                max-width: 475px;
                margin: 0;
            }}

            .app-capabilities-heading {{
                color: #E1E9F8;
                font-size: 0.75rem;
                font-weight: 750;
                letter-spacing: 0.13em;
                margin: 2.35rem 0 1.2rem;
            }}

            .app-capability {{
                display: flex;
                align-items: center;
                gap: 0.85rem;
                color: #D0DDF0;
                font-size: 0.88rem;
                margin: 1.05rem 0;
            }}

            .app-capability-icon {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 34px;
                height: 34px;
                flex: 0 0 34px;
                border-radius: 10px;
                color: #59D7FF;
                background: rgba(35, 105, 205, 0.22);
                border: 1px solid rgba(70, 151, 255, 0.22);
                font-size: 1rem;
            }}

            .app-hero-bottom {{
                color: #A5B7D7;
                font-size: 0.7rem;
                font-weight: 650;
                letter-spacing: 0.13em;
                margin-top: 2.6rem;
                border-left: 3px solid #5D8CFF;
                padding-left: 0.85rem;
            }}

            .app-auth-overline {{
                color: #AAA5FF;
                font-size: 0.7rem;
                font-weight: 750;
                letter-spacing: 0.17em;
                text-transform: uppercase;
                margin-top: 4.7rem;
            }}

            .app-auth-title {{
                color: #F6F8FF;
                font-size: 2.25rem;
                font-weight: 760;
                letter-spacing: -0.045em;
                line-height: 1.2;
                margin: 1rem 0 0.8rem;
            }}

            .app-auth-description {{
                color: #B6C5DE;
                font-size: 0.92rem;
                line-height: 1.7;
                margin: 0 0 2rem;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] label {{
                color: #E4ECFA;
                font-size: 0.85rem;
                font-weight: 650;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] input {{
                min-height: 3.2rem;
                color: #F5F8FF;
                background: rgba(12, 27, 52, 0.92);
                border: 1px solid #42618F;
                border-radius: 11px;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] input::placeholder {{
                color: #91A5C4;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] input:focus {{
                border-color: #55BFFF;
                box-shadow: 0 0 0 1px #55BFFF;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stFormSubmitButton"] button {{
                min-height: 3.25rem;
                color: #FFFFFF;
                font-weight: 700;
                border: 1px solid #438EFF;
                border-radius: 11px;
                background: linear-gradient(105deg, #5967F5 0%, #176BEE 58%, #087FD8 100%);
                box-shadow: 0 8px 24px rgba(21, 103, 235, 0.24);
                transition: all 160ms ease;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stFormSubmitButton"] button:hover {{
                border-color: #75C9FF;
                filter: brightness(1.12);
                box-shadow: 0 10px 28px rgba(21, 126, 255, 0.34);
            }}

            .app-auth-note {{
                display: flex;
                gap: 0.9rem;
                align-items: flex-start;
                background: rgba(30, 58, 100, 0.52);
                border: 1px solid rgba(84, 133, 205, 0.38);
                border-radius: 13px;
                padding: 1rem;
                color: #B9CBE4;
                font-size: 0.79rem;
                line-height: 1.65;
                margin-top: 2rem;
            }}

            .app-auth-note strong {{
                color: #F0F4FF;
            }}

            .app-lock {{
                color: #57D5FF;
                font-size: 1.35rem;
                line-height: 1.2;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stAlert"] {{
                border-radius: 11px;
            }}

            .app-footer {{
                color: #A1B4D1;
                font-size: 0.73rem;
                text-align: center;
                margin-top: 1.6rem;
                letter-spacing: 0.025em;
            }}

            @media (max-width: 850px) {{
                .main .block-container {{
                    padding: 1.4rem 1rem;
                }}

                .st-key-{APP_KEY}-hero,
                .st-key-{APP_KEY}-auth-card {{
                    height: auto;
                    min-height: 0;
                    padding: 1.8rem;
                    border-radius: 18px;

                    overflow: visible;
    }}

                .app-overline {{
                    margin-top: 1.4rem;
                }}

                .app-auth-overline {{
                    margin-top: 1.3rem;
                }}

                .app-hero-title {{
                    font-size: 2.2rem;
                }}
            }}

            @media (prefers-reduced-motion: reduce) {{
                * {{
                    scroll-behavior: auto !important;
                    transition: none !important;
                }}
            }}

            /* Login text input height */
            .st-key-{APP_KEY}-auth-card .stTextInputRootElement {{
                height: 3.2rem !important;
                min-height: 3.2rem !important;
            }}

            .st-key-{APP_KEY}-auth-card .stTextInputRootElement input {{
                height: 100% !important;
                min-height: 3.2rem !important;
                box-sizing: border-box;
            }}


            /* Final login input height override */
            .st-key-{APP_KEY}-auth-card .stTextInputRootElement {{
                height: 3.5rem !important;
                min-height: 3.5rem !important;
            }}

            .st-key-{APP_KEY}-auth-card .stTextInputRootElement input {{
                height: 3.5rem !important;
                min-height: 3.5rem !important;
                line-height: 1.4 !important;
                box-sizing: border-box !important;
            }}


            /* Corporate email input: fixed 3.5rem height */
            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] [data-baseweb="input"] {{
                height: 3.5rem !important;
                min-height: 3.5rem !important;
                max-height: 3.5rem !important;
                box-sizing: border-box !important;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] [data-baseweb="input"] > div {{
                height: 100% !important;
                box-sizing: border-box !important;
            }}

            .st-key-{APP_KEY}-auth-card [data-testid="stTextInput"] input {{
                height: 100% !important;
                min-height: 0 !important;
                box-sizing: border-box !important;
                padding-top: 0 !important;
                padding-bottom: 0 !important;
            }}

            </style>
            """,
            unsafe_allow_html=True,
        )
