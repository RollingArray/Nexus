"""
Dataset validation utilities
"""

from shared.config.constants import REQUIRED_COLUMNS


def validate_dataset(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    return missing