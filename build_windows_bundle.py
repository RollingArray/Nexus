"""
DataLense Windows Deployment Bundle Builder

Author:
-------
Ranjoy Sen

Purpose:
--------
Builds an application-only Windows deployment ZIP package
for the DataLense platform.

Responsibilities:
-----------------
- Validate required application and deployment configuration files
- Package application source and production branding
- Exclude development artefacts, local secrets, and production storage
- Generate deployment environment configuration and JWT secret
- Generate Streamlit configuration and deployment README
- Verify ZIP integrity and required package contents
"""

import hashlib
import json
import secrets
import subprocess
import zipfile

from dotenv import dotenv_values

from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
DIST_DIR = ROOT / "dist"

PRODUCTION_ENV_FILE = ROOT / ".env.prod"

SOURCE_DIRS = (
    "apps",
    "shared",
    "assets",
    "config",
    "docs",
    "templates",
    "scripts",
)

ROOT_FILES = ("requirements.txt",)

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".idea",
    ".vscode",
    ".ipynb_checkpoints",
    "node_modules",
    "dist",
    "build",
    "htmlcov",
    "test-results",
    "playwright-report",
    "storage",
    "tests",
    "experiment_notebooks",
}

EXCLUDED_FILES = {
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
    ".coverage",
    ".env",
    ".env.example",
    "secrets.toml",
    "credentials.json",
    "service-account.json",
    "LICENSE",
    "DEPLOYMENT_MANIFEST.txt",
    "install_windows.ps1",
    "validate_deployment.ps1",
    "validate_deployment.py",
    "WINDOWS_DEPLOYMENT.md",
}

EXCLUDED_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".log",
    ".tmp",
    ".bak",
    ".swp",
    ".swo",
    ".pem",
    ".key",
    ".p12",
    ".pfx",
}


def load_json(relative_path):
    with (ROOT / relative_path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_production_config(app_key):
    """Load production deployment settings from .env.prod."""

    if not PRODUCTION_ENV_FILE.is_file():
        raise FileNotFoundError(
            f"Production configuration not found: {PRODUCTION_ENV_FILE}"
        )

    values = dotenv_values(PRODUCTION_ENV_FILE)
    auth_mode_variable = f"{app_key.upper()}_AUTH_MODE"

    required = (
        "AUTH_PUBLIC_BASE_URL",
        auth_mode_variable,
        "DEPLOYMENT_PORT",
    )

    missing = [
        key for key in required
        if values.get(key) is None or not str(values[key]).strip()
    ]

    if missing:
        raise ValueError(
            "Missing production settings in .env.prod: "
            + ", ".join(missing)
        )

    public_url = str(values["AUTH_PUBLIC_BASE_URL"]).strip()
    auth_mode = str(values[auth_mode_variable]).strip().lower()

    if not public_url.startswith("https://"):
        raise ValueError("AUTH_PUBLIC_BASE_URL must use HTTPS.")

    if auth_mode != "enterprise":
        raise ValueError(
            "Production authentication mode must be enterprise."
        )

    try:
        port = int(values["DEPLOYMENT_PORT"])
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "DEPLOYMENT_PORT must be an integer."
        ) from exc

    if not 1 <= port <= 65535:
        raise ValueError(
            "DEPLOYMENT_PORT must be between 1 and 65535."
        )

    return {
        "AUTH_PUBLIC_BASE_URL": public_url,
        "AUTH_MODE_VARIABLE": auth_mode_variable,
        "AUTH_MODE": auth_mode,
        "DEPLOYMENT_PORT": port,
    }


def validate_source():
    required = (
        "requirements.txt",
        "deployable_assets/config/app.json",
        "config/auth/authentication.json",
        "config/auth/ad_profile.json",
        "config/auth/email.json",
        "apps/platform_studio/app.py",
        "shared/config/bootstrap.py",
        "shared/security/token_service.py",
    )

    missing = [filename for filename in required if not (ROOT / filename).is_file()]

    if missing:
        raise FileNotFoundError(
            "Required application files missing: " + ", ".join(missing)
        )

    app_config = load_json("deployable_assets/config/app.json")

    for key in ("app_name", "app_key"):
        value = app_config.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"config/app.json has no valid {key}.")

    auth = load_json("config/auth/authentication.json")
    ad = load_json("config/auth/ad_profile.json")
    email = load_json("config/auth/email.json")

    if not auth.get("allowed_domains"):
        raise ValueError("Authentication allowed_domains is empty.")

    if not ad.get("endpoint"):
        raise ValueError("AD profile endpoint is missing.")

    if not email.get("smtp", {}).get("host"):
        raise ValueError("SMTP host is missing.")

    return app_config


def should_exclude(relative_path):
    parts = relative_path.parts
    name = relative_path.name

    if "storage" in parts:
        return True

    if any(part in EXCLUDED_DIRS for part in parts[:-1]):
        return True

    if name in EXCLUDED_FILES:
        return True

    if name.startswith(".env"):
        return True

    if relative_path.suffix.lower() in EXCLUDED_SUFFIXES:
        return True

    if ".backup_" in name or ".before_date_fix_" in name:
        return True

    return False


def generate_deployment_identity():
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    commit_hash = result.stdout.strip().lower()[:8]

    if len(commit_hash) != 8 or any(
        character not in "0123456789abcdef" for character in commit_hash
    ):
        raise RuntimeError("Could not determine a valid Git commit hash.")

    build_id = secrets.token_hex(3)
    return f"{timestamp}.{commit_hash}.{build_id}"


def make_production_env(config, app_name):
    jwt_secret = secrets.token_urlsafe(48)

    return (
        f"# {app_name} production environment\n"
        f"AUTH_JWT_SECRET={jwt_secret}\n"
        f"AUTH_PUBLIC_BASE_URL={config['AUTH_PUBLIC_BASE_URL']}\n"
        f"{config['AUTH_MODE_VARIABLE']}={config['AUTH_MODE']}\n"
    )

def make_streamlit_config(config):
    return f"""[theme]
base = "dark"
primaryColor = "#CE1126"
backgroundColor = "#111111"
secondaryBackgroundColor = "#1E1E1E"
textColor = "#FFFFFF"
font = "sans serif"

[server]
headless = true
address = "0.0.0.0"
port = {config['DEPLOYMENT_PORT']}
runOnSave = false
fileWatcherType = "none"
enableCORS = true
enableXsrfProtection = true
"""

def make_readme(app_name, auth_mode_variable, config):
    return f"""# {app_name} Deployment

Application: {app_name}

Application URL: {config['AUTH_PUBLIC_BASE_URL']}/

Deployment port: {config['DEPLOYMENT_PORT']}

## Important

- Use Python 3.11 (64-bit).
- Ensure the machine can access the configured Python package index.
- The deployment package does not include or replace the production storage directory.
- Preserve the existing production storage directory and its contents.
- The `.env` file contains the production JWT secret. Keep it confidential.
- Never commit, share, or expose the `.env` file.
- The deployment package includes a generated production `.env` file.
- `.env.example` is a configuration reference, not the production environment file.

## Create an isolated environment

### macOS / Linux

Create the environment using `python3.11 -m venv .venv`.

Activate it using `source .venv/bin/activate`.

Install dependencies using `python -m pip install -r requirements.txt`.

### Windows PowerShell

Create the environment using `py -3.11 -m venv .venv`.

Activate it using `.\.venv\Scripts\Activate.ps1`.

Install dependencies using `python -m pip install -r requirements.txt`.

## Environment configuration

The application automatically loads environment variables from the `.env` file
at startup using `python-dotenv`.

The production configuration includes:

- `AUTH_JWT_SECRET`: A unique JWT signing secret generated for this deployment.
- `AUTH_PUBLIC_BASE_URL`: The public application URL used to construct sign-in links.
- `{auth_mode_variable}=enterprise`: Selects enterprise authentication.

Operating-system environment variables take precedence over values in `.env`.

If `.env` is modified, restart the application for changes to take effect.
Do not regenerate or replace the production JWT secret during routine restarts.

## Production data

The deployment package deliberately excludes the `storage` directory.

Preserve the existing production storage directory and its contents during
deployment. Application deployment must not overwrite or initialize production data.

## Application startup

The deployment team should use its approved application startup procedure.
"""

def collect_files():
    files = []

    for directory in SOURCE_DIRS:
        base = ROOT / directory

        if not base.is_dir():
            print(f"[INFO] Optional source directory not found: {directory}")
            continue

        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.is_symlink():
                continue

            relative = path.relative_to(ROOT)

            if should_exclude(relative):
                continue

            # Deployment branding replaces development branding.
            if relative == Path("config/app.json"):
                continue

            if relative.parts[:2] == ("assets", "logos"):
                continue

            files.append(path)

    for filename in ROOT_FILES:
        path = ROOT / filename

        if path.is_file() and not should_exclude(Path(filename)):
            files.append(path)

    deployment_config = ROOT / "deployable_assets/config/app.json"
    deployment_logos = ROOT / "deployable_assets/logos"

    if not deployment_config.is_file():
        raise FileNotFoundError(
            f"Deployment configuration missing: {deployment_config}"
        )

    required_logos = ("app_logo.svg", "org_logo.svg")
    for logo in required_logos:
        if not (deployment_logos / logo).is_file():
            raise FileNotFoundError(
                f"Deployment logo missing: {deployment_logos / logo}"
            )

    files.append(deployment_config)

    for logo_path in sorted(deployment_logos.iterdir()):
        if logo_path.is_file() and not should_exclude(
            Path("deployable_assets/logos") / logo_path.name
        ):
            files.append(logo_path)

    return sorted(set(files))


def verify_bundle(zip_path, app_key, deployment_identity, config):
    root_name = ROOT.name

    with zipfile.ZipFile(zip_path, "r") as archive:
        bad_member = archive.testzip()

        if bad_member:
            raise RuntimeError(f"ZIP integrity failure: {bad_member}")

        names = archive.namelist()
        name_set = set(names)
        if len(names) != len(name_set):
            raise RuntimeError("Duplicate paths found in ZIP archive.")

        forbidden_names = {
            "LICENSE",
            "DEPLOYMENT_MANIFEST.txt",
            "install_windows.ps1",
            "validate_deployment.ps1",
            "validate_deployment.py",
            "WINDOWS_DEPLOYMENT.md",
        }

        forbidden = []

        for name in names:
            parts = PurePosixPath(name).parts
            filename = PurePosixPath(name).name

            if "storage" in parts:
                forbidden.append(name)

            if ".git" in parts or ".venv" in parts:
                forbidden.append(name)

            if filename in forbidden_names:
                forbidden.append(name)

            if filename == ".env.prod":
                forbidden.append(name)

            if filename == ".env" and name != f"{root_name}/.env":
                forbidden.append(name)

        if forbidden:
            raise RuntimeError(
                "Forbidden content found in ZIP: " + ", ".join(forbidden)
            )

        required = (
            f"{root_name}/requirements.txt",
            f"{root_name}/apps/platform_studio/app.py",
            f"{root_name}/config/app.json",
            f"{root_name}/assets/logos/app_logo.svg",
            f"{root_name}/assets/logos/org_logo.svg",
            f"{root_name}/config/auth/authentication.json",
            f"{root_name}/.env",
            f"{root_name}/.env.example",
            f"{root_name}/.streamlit/config.toml",
            f"{root_name}/README.md",
        )

        missing = [name for name in required if name not in name_set]

        if missing:
            raise RuntimeError("Required files missing from ZIP: " + ", ".join(missing))

        packaged_config = json.loads(
            archive.read(f"{root_name}/config/app.json").decode("utf-8")
        )
        if packaged_config.get("app_version") != deployment_identity:
            raise RuntimeError(
                "Packaged app_version does not match deployment identity."
            )

        env_content = archive.read(f"{root_name}/.env").decode("utf-8")

        expected_mode = f"{config['AUTH_MODE_VARIABLE']}={config['AUTH_MODE']}"

        if "AUTH_JWT_SECRET=" not in env_content:
            raise RuntimeError("Generated .env has no JWT secret.")

        secret_line = next(
            line
            for line in env_content.splitlines()
            if line.startswith("AUTH_JWT_SECRET=")
        )

        if len(secret_line.split("=", 1)[1].encode("utf-8")) < 32:
            raise RuntimeError("Generated JWT secret is too short.")

        if expected_mode not in env_content:
            raise RuntimeError("Generated .env is not in enterprise mode.")

        if config["AUTH_PUBLIC_BASE_URL"] not in env_content:
            raise RuntimeError("Production URL missing from generated .env.")


def main():
    app_config = validate_source()
    app_key = app_config["app_key"].strip().lower()

    production_config = load_production_config(app_key)
    auth_mode_variable = production_config["AUTH_MODE_VARIABLE"]

    deployment_identity = generate_deployment_identity()
    app_config["app_version"] = deployment_identity

    source_files = collect_files()

    if not source_files:
        raise RuntimeError("No application source files found.")

    generated = {
        ".env": make_production_env(
            production_config,
            app_config["app_name"],
        ),
        ".env.example": (
            "# Template only. Production .env is generated separately.\n"
            f"AUTH_PUBLIC_BASE_URL={production_config['AUTH_PUBLIC_BASE_URL']}\n"
            f"{auth_mode_variable}={production_config['AUTH_MODE']}\n"
            "AUTH_JWT_SECRET=<GENERATED_FOR_THIS_DEPLOYMENT>\n"
        ),
        ".streamlit/config.toml": make_streamlit_config(production_config),
        "README.md": make_readme(
            app_config["app_name"],
            auth_mode_variable,
            production_config,
        ),
    }

    DIST_DIR.mkdir(parents=True, exist_ok=True)

    zip_path = DIST_DIR / f"{app_key}_{deployment_identity}.zip"
    total_bytes = 0

    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
    ) as archive:

        for path in source_files:
            relative = path.relative_to(ROOT)

            if relative == Path("deployable_assets/config/app.json"):
                package_relative = Path("config/app.json")
            elif relative.parts[:2] == ("deployable_assets", "logos"):
                package_relative = Path("assets/logos") / relative.name
            else:
                package_relative = relative

            archive_name = (
                PurePosixPath(ROOT.name) / package_relative.as_posix()
            ).as_posix()

            if relative == Path("deployable_assets/config/app.json"):
                encoded = (
                    json.dumps(app_config, indent=2, ensure_ascii=False) + "\n"
                ).encode("utf-8")
                archive.writestr(archive_name, encoded)
                total_bytes += len(encoded)
            else:
                archive.write(path, archive_name)
                total_bytes += path.stat().st_size

        for relative_name, content in sorted(generated.items()):
            archive_name = (
                PurePosixPath(ROOT.name) / relative_name
            ).as_posix()

            encoded = content.encode("utf-8")
            archive.writestr(archive_name, encoded)
            total_bytes += len(encoded)

    verify_bundle(
        zip_path,
        app_key,
        deployment_identity,
        production_config,
    )

    with zipfile.ZipFile(zip_path, "r") as archive:
        member_count = len(archive.namelist())

    print("\n========== APPLICATION WINDOWS BUNDLE ==========")
    print(f"Application        : {app_config['app_name']}")
    print(f"Deployment Identity: {deployment_identity}")
    print(f"Authentication     : {production_config['AUTH_MODE']}")
    print(f"Environment key    : {auth_mode_variable}")
    print(f"Production URL     : {production_config['AUTH_PUBLIC_BASE_URL']}")
    print(f"Deployment port    : {production_config['DEPLOYMENT_PORT']}")
    print(f"Source files       : {len(source_files)}")
    print(f"Generated files    : {len(generated)}")
    print(f"Total ZIP members  : {member_count}")
    print(f"Uncompressed size  : {total_bytes / (1024 * 1024):.2f} MB")
    print(f"ZIP size           : {zip_path.stat().st_size / (1024 * 1024):.2f} MB")
    print(f"ZIP location       : {zip_path}")
    print("ZIP integrity      : PASSED")
    print("Storage exclusion  : VERIFIED")
    print("Unwanted scripts   : EXCLUDED")
    print("Production .env    : INCLUDED")
    print("JWT secret         : GENERATED (value hidden)")
    print("Local .env         : EXCLUDED")
    print("Production config  : .env.prod (not packaged)")
    print("\nBundle build completed.")

if __name__ == "__main__":
    main()
