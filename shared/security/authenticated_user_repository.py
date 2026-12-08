"""Safe persistence adapter for users created through verified sign-in."""

import json
import os
import tempfile
import uuid
from datetime import datetime
from pathlib import Path

from filelock import FileLock

from shared.config.constants import USERS_PATH, USER_ID_PREFIX
from shared.domain.models.user_model import UserModel


class AuthenticatedUserRepository:
    """Find or provision users only after successful identity verification.

    The existing users.json list schema is retained. Writes are protected
    across processes and published atomically.
    """

    AD_PROFILE_FIELDS = (
        "userId", "firstName", "lastName", "fullName",
        "designation", "department", "email", "country",
        "company", "manager",
    )

    def __init__(self, file_path: str | Path | None = None) -> None:
        self._file_path = Path(file_path or USERS_PATH)
        self._lock = FileLock(str(self._file_path) + ".lock")

    def find_or_create_verified_user(
        self,
        email: str,
        display_name: str,
        ad_profile: dict[str, str] | None = None,
    ) -> UserModel:
        """Update an existing identity or create a verified new user."""

        normalized_email = email.strip().lower()
        normalized_name = display_name.strip()

        if normalized_email.count("@") != 1:
            raise ValueError("A valid verified email address is required.")

        if not normalized_name:
            raise ValueError("A verified display name is required.")

        normalized_profile = None
        if ad_profile is not None:
            if not isinstance(ad_profile, dict):
                raise ValueError("A valid AD profile is required.")

            missing = [
                field for field in self.AD_PROFILE_FIELDS
                if field not in ad_profile
            ]
            if missing or any(
                not isinstance(ad_profile.get(field), str)
                for field in self.AD_PROFILE_FIELDS
            ):
                raise ValueError("The AD profile is incomplete or invalid.")

            profile_email = ad_profile["email"].strip().lower()
            if profile_email != normalized_email:
                raise ValueError("The AD profile email does not match the verified email.")

            normalized_profile = {
                field: ad_profile[field]
                for field in self.AD_PROFILE_FIELDS
            }

        with self._lock:
            records = self._read_records()

            existing = next(
                (
                    record for record in records
                    if isinstance(record.get("email"), str)
                    and record["email"].strip().lower() == normalized_email
                ),
                None,
            )

            now = datetime.now()

            if existing is not None:
                # Preserve the stable DataLense user ID and creation date.
                existing["display_name"] = normalized_name
                existing["last_login"] = now.isoformat()
                user_record = existing
            else:
                user_record = {
                    "user_id": f"{USER_ID_PREFIX}_{uuid.uuid4()}",
                    "email": normalized_email,
                    "display_name": normalized_name,
                    "created_on": now.isoformat(),
                    "last_login": now.isoformat(),
                }
                records.append(user_record)

            # Keep the application email normalized. Preserve the stable
            # user ID and creation date of existing records.
            user_record["email"] = normalized_email

            # A verified login refreshes the complete AD profile.
            # Older callers without a profile do not erase an existing one.
            if normalized_profile is not None:
                user_record["ad_profile"] = normalized_profile

            self._atomic_write(records)

            return self._to_user_model(user_record)

    def find_by_user_id(self, user_id: str) -> UserModel | None:
        """Find a persisted user by stable application ID."""
        with self._lock:
            records = self._read_records()
            record = next(
                (item for item in records if item.get("user_id") == user_id),
                None,
            )
            return self._to_user_model(record) if record else None

    def find_by_email(self, email: str) -> UserModel | None:
        normalized_email = email.strip().lower()

        with self._lock:
            records = self._read_records()

            record = next(
                (
                    item for item in records
                    if isinstance(item.get("email"), str)
                    and item["email"].strip().lower() == normalized_email
                ),
                None,
            )

            return self._to_user_model(record) if record else None

    def _read_records(self) -> list[dict]:
        if not self._file_path.exists():
            raise FileNotFoundError(
                f"User repository does not exist: {self._file_path}"
            )

        try:
            with self._file_path.open("r", encoding="utf-8") as file:
                records = json.load(file)
        except json.JSONDecodeError as error:
            raise RuntimeError(
                "User repository contains invalid JSON; no changes were made."
            ) from error

        if not isinstance(records, list):
            raise RuntimeError(
                "User repository must contain a JSON list."
            )

        if any(not isinstance(record, dict) for record in records):
            raise RuntimeError(
                "User repository contains an invalid user record."
            )

        return records

    def _atomic_write(self, records: list[dict]) -> None:
        self._file_path.parent.mkdir(parents=True, exist_ok=True)

        descriptor, temporary_path = tempfile.mkstemp(
            prefix=f".{self._file_path.name}.",
            suffix=".tmp",
            dir=self._file_path.parent,
            text=True,
        )

        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as file:
                json.dump(records, file, indent=4)
                file.write("\n")
                file.flush()
                os.fsync(file.fileno())

            os.replace(temporary_path, self._file_path)

        except Exception:
            try:
                os.unlink(temporary_path)
            except FileNotFoundError:
                pass
            raise

    @staticmethod
    def _to_user_model(record: dict) -> UserModel:
        def parse_datetime(value):
            if not value:
                return None
            if isinstance(value, datetime):
                return value
            return datetime.fromisoformat(value)

        return UserModel(
            user_id=record["user_id"],
            email=record.get("email"),
            display_name=record.get("display_name"),
            created_on=parse_datetime(record.get("created_on")),
            last_login=parse_datetime(record.get("last_login")),
            ad_profile=record.get("ad_profile"),
        )
