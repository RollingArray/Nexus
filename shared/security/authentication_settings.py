"""Authentication configuration loaded from application settings."""

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class AuthenticationSettings:
    allowed_domains: tuple[str, ...]
    token_algorithm: str
    token_expiration_minutes: int
    magic_link_expiration_minutes: int

    @classmethod
    def load(cls, path: str | Path | None = None):
        """Load authentication settings from JSON configuration."""

        if path is None:
            path = (
                Path(__file__).resolve().parents[2]
                / "config"
                / "auth"
                / "authentication.json"
            )

        config_path = Path(path)

        with config_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        domains = data.get("allowed_domains", [])
        token = data.get("token", {})
        magic_link = data.get("magic_link", {})

        if not isinstance(domains, list) or not domains:
            raise ValueError("At least one allowed email domain is required.")

        normalized_domains = tuple(
            domain.strip().lower()
            for domain in domains
            if isinstance(domain, str) and domain.strip()
        )

        if len(normalized_domains) != len(domains):
            raise ValueError("Allowed email domains contain invalid entries.")

        algorithm = token.get("algorithm", "HS256")
        if algorithm != "HS256":
            raise ValueError("Only HS256 is supported for application JWTs.")

        token_expiry = int(token.get("expiration_minutes", 0))
        magic_expiry = int(magic_link.get("expiration_minutes", 0))

        if token_expiry <= 0:
            raise ValueError("JWT expiration must be greater than zero.")

        if magic_expiry <= 0:
            raise ValueError("Magic-link expiration must be greater than zero.")

        return cls(
            allowed_domains=normalized_domains,
            token_algorithm=algorithm,
            token_expiration_minutes=token_expiry,
            magic_link_expiration_minutes=magic_expiry,
        )

    def is_email_domain_allowed(self, email: str) -> bool:
        """Check an email against the configured domain allowlist."""

        normalized = email.strip().lower()

        if normalized.count("@") != 1:
            return False

        local_part, domain = normalized.rsplit("@", 1)

        if not local_part or not domain:
            return False

        return domain in self.allowed_domains
