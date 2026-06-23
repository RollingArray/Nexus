"""
DataLense Environment Validation

Purpose:
--------
Validates deployment readiness
for DataLense.

Usage:
------
python validate_datalense_environment.py
"""

import sys
import platform
import importlib

# ============================================================
# CONFIGURATION
# ============================================================

REQUIRED_PACKAGES = {

    # UI
    "streamlit": "1.46.1",
    "plotly": "6.1.2",

    # Data
    "pandas": "2.3.0",
    "numpy": "1.26.4",
    "openpyxl": "3.1.5",
    "xlsxwriter": "3.2.5",

    # ML
    "sklearn": "1.7.0",
    "joblib": "1.5.1",
    "xgboost": "2.1.4",

    # Embeddings
    "torch": "2.2.2",
    "transformers": "4.39.3",
    "sentence_transformers": "2.6.1"
}

failed = False

# ============================================================
# HEADER
# ============================================================

print("\n")
print("=" * 80)
print("DataLense Environment Validation")
print("=" * 80)

# ============================================================
# SYSTEM INFO
# ============================================================

print("\n[System Information]")

print(
    f"OS                : "
    f"{platform.system()} "
    f"{platform.release()}"
)

print(
    f"Architecture      : "
    f"{platform.machine()}"
)

print(
    f"Python Version    : "
    f"{platform.python_version()}"
)

# ============================================================
# PYTHON VERSION
# ============================================================

print("\n[Python Validation]")

major = sys.version_info.major
minor = sys.version_info.minor

if major == 3 and minor == 11:

    print(
        "[PASS] Python 3.11 detected"
    )

else:

    failed = True

    print(
        f"[FAIL] Python "
        f"{major}.{minor} detected. "
        f"Python 3.11.x required."
    )

# ============================================================
# PACKAGE VALIDATION
# ============================================================

print("\n[Package Validation]")

for package, expected_version in (
    REQUIRED_PACKAGES.items()
):

    try:

        module = importlib.import_module(
            package
        )

        installed_version = getattr(
            module,
            "__version__",
            "Unknown"
        )

        print(
            f"[PASS] "
            f"{package:<25} "
            f"{installed_version}"
        )

    except Exception as ex:

        failed = True

        print(
            f"[FAIL] "
            f"{package:<25} "
            f"{str(ex)}"
        )

# ============================================================
# XGBOOST VALIDATION
# ============================================================

print("\n[XGBoost Runtime Validation]")

try:

    from xgboost import (
        XGBClassifier
    )

    model = XGBClassifier()

    print(
        "[PASS] XGBoost runtime loaded"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] XGBoost runtime: "
        f"{ex}"
    )

# ============================================================
# TORCH VALIDATION
# ============================================================

print("\n[Torch Runtime Validation]")

try:

    import torch

    print(
        f"[PASS] Torch loaded "
        f"(CUDA Available: "
        f"{torch.cuda.is_available()})"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] Torch runtime: "
        f"{ex}"
    )

# ============================================================
# SENTENCE TRANSFORMERS
# ============================================================

print("\n[Sentence Transformer Validation]")

try:

    from sentence_transformers import (
        SentenceTransformer
    )

    print(
        "[PASS] Sentence Transformers loaded"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] Sentence Transformers: "
        f"{ex}"
    )

# ============================================================
# STREAMLIT VALIDATION
# ============================================================

print("\n[Streamlit Validation]")

try:

    import streamlit

    print(
        f"[PASS] Streamlit "
        f"{streamlit.__version__}"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] Streamlit: "
        f"{ex}"
    )

# ============================================================
# DATALENSE IMPORT VALIDATION
# ============================================================

print("\n[DataLense Validation]")

try:

    from apps.platform_studio.app import (
        main
    )

    print(
        "[PASS] DataLense application imports successfully"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] DataLense import: "
        f"{ex}"
    )

# ============================================================
# SUMMARY
# ============================================================

print("\n")
print("=" * 80)

if failed:

    print(
        "ENVIRONMENT STATUS: FAILED"
    )

    print(
        "One or more validations failed."
    )

else:

    print(
        "ENVIRONMENT STATUS: PASSED"
    )

    print(
        "DataLense deployment environment is ready."
    )

print("=" * 80)
print("\n")
