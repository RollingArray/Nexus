"""
Markdown Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Markdown file loading
utilities.
"""

from pathlib import Path


# ============================================================
# LOAD MARKDOWN FILE
# ============================================================

def load_markdown_file(
    file_path: str
) -> str:

    path = Path(
        file_path
    )

    if not path.exists():

        return (
            f"# Documentation Missing\n\n"
            f"File not found:\n\n"
            f"`{file_path}`"
        )

    return path.read_text(
        encoding="utf-8"
    )