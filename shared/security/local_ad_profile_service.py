"""
Local AD Profile Service
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides synthetic corporate directory profiles for local development.

Responsibilities:
-----------------
- Resolve user identity using the local development provider
- Return synthetic directory profile attributes
"""

import hashlib
import re

from shared.config.constants import ORG_NAME


class LocalADProfileService:
    """Return a deterministic synthetic profile without contacting corporate AD."""

    REQUIRED_FIELDS = (
        "userId",
        "firstName",
        "lastName",
        "fullName",
        "designation",
        "department",
        "email",
        "country",
        "company",
        "manager",
    )

    def get_user_profile(self, email: str) -> dict[str, str]:
        """Build a stable development profile for a permitted email."""

        normalized_email = email.strip().lower()

        if normalized_email.count("@") != 1:
            raise ValueError("A valid email address is required.")

        local_part = normalized_email.split("@", 1)[0]

        if not re.fullmatch(r"[a-z0-9._-]+", local_part):
            raise ValueError("A valid email address is required.")

        name_parts = [
            part.capitalize()
            for part in re.split(r"[._-]+", local_part)
            if part
        ]

        if not name_parts:
            raise ValueError("A valid email username is required.")

        first_name = name_parts[0]
        last_name = " ".join(name_parts[1:]) if len(name_parts) > 1 else "Developer"
        full_name = f"{first_name} {last_name}"

        employee_hash = hashlib.sha256(
            normalized_email.encode("utf-8")
        ).hexdigest()[:10].upper()

        return {
            "userId": f"DEV-{employee_hash}",
            "firstName": first_name,
            "lastName": last_name,
            "fullName": full_name,
            "designation": "Development User",
            "department": "Digital Technology",
            "email": normalized_email,
            "country": "Development",
            "company": f"{ORG_NAME} Development",
            "manager": "Local Development Administrator",
        }
