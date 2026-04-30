"""
Training Studio Entry Point
"""

import streamlit as st
from apps.training_studio.ui.dataset_screen import render_dataset_screen

st.set_page_config(page_title="Training Studio", layout="wide")

render_dataset_screen()