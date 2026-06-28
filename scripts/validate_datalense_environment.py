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
import os
import platform
import importlib
from importlib.metadata import (
    version,
    PackageNotFoundError
)

# ============================================================
# PROJECT PATH
# ============================================================

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        CURRENT_DIR,
        ".."
    )
)

if PROJECT_ROOT not in sys.path:

    sys.path.insert(
        0,
        PROJECT_ROOT
    )

# ============================================================
# CONFIGURATION
# ============================================================

# ============================================================
# LOAD REQUIREMENTS
# ============================================================

PACKAGE_IMPORTS = {

    "scikit-learn":
        "sklearn",

    "sentence-transformers":
        "sentence_transformers",

    "streamlit-local-storage":
        "streamlit_local_storage"
}


def load_requirements():

    requirements = {}

    requirements_path = os.path.join(
        PROJECT_ROOT,
        "requirements.txt"
    )

    with open(

        requirements_path,

        "r",

        encoding="utf-8"

    ) as file:

        for line in file:

            line = line.strip()

            if (

                not line

                or line.startswith("#")

            ):

                continue

            package, version = (
                line.split("==")
            )

            import_name = (
                PACKAGE_IMPORTS.get(
                    package,
                    package.replace("-", "_")
                )
            )

            requirements[
                import_name
            ] = version

    return requirements


REQUIRED_PACKAGES = (
    load_requirements()
)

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

        try:

            installed_version = version(

                package.replace(
                    "_",
                    "-"
                )

            )

        except PackageNotFoundError:

            installed_version = getattr(

                module,

                "__version__",

                None
            )

        if installed_version is None:

            print(

                f"[WARN] "

                f"{package:<30}"

                "Version unavailable"

            )

            continue

        if installed_version == expected_version:

            print(

                f"[PASS] "

                f"{package:<30}"

                f"{installed_version}"

            )

        else:

            failed = True

            print(

                f"[FAIL] "

                f"{package:<30}"

                f"{installed_version}"

                f" (Expected {expected_version})"

            )

    except Exception as ex:

        failed = True

        print(

            f"[FAIL] "

            f"{package:<30}"

            f"{str(ex)}"

        )

# ============================================================
# DIRECTORY VALIDATION
# ============================================================

print("\n[Directory Validation]")

directories = [

    "assets",

    "storage",

    "storage/users",

    "storage/datasets",

    "storage/metadata",

    "storage/models",

    "storage/validation_runs",

]

for directory in directories:

    if os.path.isdir(
        directory
    ):

        print(

            f"[PASS] "

            f"{directory}"

        )

    else:

        failed = True

        print(

            f"[FAIL] "

            f"{directory}"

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
# PROJECT BOOTSTRAP VALIDATION
# ============================================================

print("\n[Project Bootstrap Validation]")

try:

    from shared.config.path_setup import (
        setup_project_path
    )

    from shared.config.bootstrap import (
        bootstrap
    )

    setup_project_path()

    bootstrap()

    print(
        "[PASS] Project bootstrap completed successfully"
    )

except Exception as ex:

    failed = True

    print(
        f"[FAIL] Project bootstrap: {ex}"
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
