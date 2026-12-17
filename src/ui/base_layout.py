import streamlit as st


def style_background_home():
    st.markdown(
        """
        <style>
            .stApp {
                background: #5865F2 !important;
            }

            .stApp:has(.home-screen-marker) .block-container {
                box-sizing: border-box;
                width: 100%;
                max-width: 900px;
                min-height: 100svh;
                padding: 0.6rem 1.25rem 0.5rem !important;
            }

            .stApp:has(.home-screen-marker) .block-container
            > div[data-testid="stVerticalBlock"] {
                min-height: calc(100svh - 1.1rem);
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                gap: 0.35rem;
            }

            .stApp:has(.home-screen-marker) div[data-testid="stColumn"] {
                box-sizing: border-box;
                background-color: #E0E3FF !important;
                padding: clamp(1rem, 2.7vw, 2rem) !important;
                border-radius: clamp(2rem, 4vw, 3.25rem) !important;
            }

            .home-screen-marker {
                display: none;
            }

            .home-brand {
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                margin: 0 !important;
                text-align: center;
            }

            .home-brand img {
                height: 68px;
                width: auto;
                object-fit: contain;
            }

            .home-brand h1 {
                color: #E0E3FF !important;
                font-size: clamp(2.15rem, 4vw, 3rem) !important;
                line-height: 0.95 !important;
                margin: 0 !important;
            }

            .stApp:has(.home-screen-marker) [data-testid="stImage"] img {
                max-height: 112px;
                object-fit: contain;
            }

            @media (max-height: 760px) {
                .stApp:has(.home-screen-marker) .block-container {
                    padding-top: 0.3rem !important;
                    padding-bottom: 0.3rem !important;
                }

                .stApp:has(.home-screen-marker) .block-container
                > div[data-testid="stVerticalBlock"] {
                    min-height: calc(100svh - 0.6rem);
                    gap: 0.2rem;
                }

                .home-brand img {
                    height: 52px;
                }

                .stApp:has(.home-screen-marker) div[data-testid="stColumn"] {
                    padding: 0.85rem !important;
                }

                .stApp:has(.home-screen-marker) [data-testid="stImage"] img {
                    max-height: 82px;
                }
            }

            @media (max-width: 640px) {
                .stApp:has(.home-screen-marker) .block-container {
                    padding-left: 0.75rem !important;
                    padding-right: 0.75rem !important;
                }

                .stApp:has(.home-screen-marker) div[data-testid="stColumn"] {
                    padding: 1rem !important;
                    border-radius: 2rem !important;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
            .stApp {
                background: #E0E3FF !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
            

            /*hide top bar of streamlit*/

          #MainMenu, footer,header{
           visibility: hidden;
          }

            .block-container {
                padding-top: 0.8rem !important;
                padding-bottom: 0.6rem !important;
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.05 !important;
                margin-bottom: 0 !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 0.95 !important;
                margin-bottom: 0 !important;
            }

            h3, h4, p {
                font-family: 'Outfit', sans-serif;
            }

            button {
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button[kind="tertiary"] {
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button:hover {
                transform: scale(1.05);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
