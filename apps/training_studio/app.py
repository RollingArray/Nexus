"""
Training Studio Entry Point
"""

import sys
import os

# --------------------------------------------------
# BOOTSTRAP: Make project root visible to Python
# --------------------------------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)   # insert at 0 = higher priority

# --------------------------------------------------
# NOW safe to import shared modules
# --------------------------------------------------
from shared.config.path_setup import setup_project_path
setup_project_path()

import streamlit as st
from apps.training_studio.ui.dataset_screen import render_dataset_screen


st.set_page_config(page_title="Training Studio", layout="wide")

render_dataset_screen()