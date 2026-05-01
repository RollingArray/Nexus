"""
Ensures project root is always available in sys.path
Used across apps for consistent imports
"""
import sys
import os

def setup_project_path():
    """
    Adds project root to sys.path so absolute imports work.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # go up to project root
    project_root = os.path.abspath(os.path.join(current_dir, "../../"))

    if project_root not in sys.path:
        sys.path.insert(0, project_root)