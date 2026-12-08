"""Secure, expiring and single-use magic-link token storage."""

import hashlib
import secrets
import threading
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True, slots=True)
class MagicLinkRecord:
    email: str
    expires_at: datetime


class MagicLinkStore:
    """Thread-safe in-memory store containing only hashed magic-link tokens."""

    def __init__(self, expiration_minutes: int = 5) -> None:
        if expiration_minutes <= 0:
            raise ValueError(
                "Magic-link expiration must be greater than zero."
            )

        self._expiration = timedelta(minutes=expiration_minutes)
        self._records: dict[str, MagicLinkRecord] = {}
        self._lock = threading.Lock()

    @staticmethod
    def _hash_token(token: str) -> str:
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def create(self, email: str) -> str:
        """Create a random token and store only its SHA-256 hash."""

        normalized_email = email.strip().lower()

        if normalized_email.count("@") != 1:
            raise ValueError("A valid email address is required.")

        token = secrets.token_urlsafe(32)
        token_hash = self._hash_token(token)

        record = MagicLinkRecord(
            email=normalized_email,
            expires_at=datetime.now(timezone.utc) + self._expiration,
        )

        with self._lock:
            self._cleanup_expired_locked()
            self._records[token_hash] = record

        return token

    def get_email(self, token: str) -> str | None:
        """Look up a valid token without consuming it."""

        if not isinstance(token, str) or not token:
            return None

        token_hash = self._hash_token(token)

        with self._lock:
            record = self._records.get(token_hash)

            if record is None:
                return None

            if record.expires_at <= datetime.now(timezone.utc):
                self._records.pop(token_hash, None)
                return None

            return record.email

    def consume(self, token: str) -> str | None:
        """Atomically consume a valid token. A token succeeds only once."""

        if not isinstance(token, str) or not token:
            return None

        token_hash = self._hash_token(token)

        with self._lock:
            record = self._records.pop(token_hash, None)

            if record is None:
                return None

            if record.expires_at <= datetime.now(timezone.utc):
                return None

            return record.email

    def revoke(self, token: str) -> None:
        """Invalidate a token before its normal expiration."""

        if not isinstance(token, str) or not token:
            return

        token_hash = self._hash_token(token)

        with self._lock:
            self._records.pop(token_hash, None)

    def _cleanup_expired_locked(self) -> None:
        """Remove expired records. Caller must hold the lock."""

        now = datetime.now(timezone.utc)

        expired = [
            token_hash
            for token_hash, record in self._records.items()
            if record.expires_at <= now
        ]

        for token_hash in expired:
            self._records.pop(token_hash, None)

    def __len__(self) -> int:
        with self._lock:
            self._cleanup_expired_locked()
            return len(self._records)
