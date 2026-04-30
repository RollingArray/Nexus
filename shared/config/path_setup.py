"""
Ensures project root is always available in sys.path
Used across apps for consistent imports
"""

import sys
import os


def setup_project_path():
    """
    Adds project root to sys.path if not already present.
    Safe to call multiple times.
    """
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

    if root not in sys.path:
        sys.path.insert(0, root)