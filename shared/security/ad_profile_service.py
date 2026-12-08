"""Collins AD profile lookup, following the FORGE integration contract."""

import json
import ssl
from pathlib import Path
from typing import Any

import httpx
import truststore


DEFAULT_AD_ENDPOINT = (
    "https://blr1wkudpr1.utcapp.com/ADXUAPI/api/AD/user"
)


class ADProfileLookupError(Exception):
    """Raised when a corporate directory profile cannot be verified."""


class ADProfileService:
    """Retrieve and validate a corporate AD user profile."""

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

    def __init__(
        self,
        endpoint: str | None = None,
        timeout_seconds: float | None = None,
        client: httpx.Client | None = None,
        config_path: str | Path | None = None,
    ) -> None:
        if config_path is None:
            config_path = (
                Path(__file__).resolve().parents[2]
                / "config"
                / "auth"
                / "ad_profile.json"
            )

        with Path(config_path).open("r", encoding="utf-8") as file:
            configuration = json.load(file)

        configured_endpoint = configuration.get("endpoint")
        configured_timeout = configuration.get("timeout_seconds", 10)

        resolved_endpoint = endpoint or configured_endpoint
        resolved_timeout = (
            timeout_seconds
            if timeout_seconds is not None
            else configured_timeout
        )

        if (
            not isinstance(resolved_endpoint, str)
            or not resolved_endpoint.strip()
        ):
            raise ValueError("A valid AD endpoint must be configured.")

        try:
            resolved_timeout = float(resolved_timeout)
        except (TypeError, ValueError) as error:
            raise ValueError("AD timeout must be a positive number.") from error

        if resolved_timeout <= 0:
            raise ValueError("AD timeout must be a positive number.")

        self._endpoint = resolved_endpoint.strip()
        self._timeout_seconds = resolved_timeout
        self._owns_client = client is None

        if client is None:
            ssl_context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            self._client = httpx.Client(
                timeout=self._timeout_seconds,
                verify=ssl_context,
            )
        else:
            self._client = client

    def get_user_profile(self, email: str) -> dict[str, Any]:
        """Look up a profile and require an exact normalized email match."""

        normalized_email = self._normalize_email(email)

        if normalized_email.count("@") != 1:
            raise ValueError("A valid email address is required.")

        try:
            response = self._client.get(
                self._endpoint,
                params={"email": normalized_email},
                headers={"Accept": "application/json"},
                timeout=self._timeout_seconds,
            )
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as error:
            raise ADProfileLookupError(
                "Unable to retrieve the corporate directory profile."
            ) from error

        if not isinstance(payload, dict):
            raise ADProfileLookupError(
                "The corporate directory returned an invalid profile."
            )

        profile = payload.get("data", payload)

        if not isinstance(profile, dict):
            raise ADProfileLookupError(
                "The corporate directory returned an invalid profile."
            )

        missing = [
            field for field in self.REQUIRED_FIELDS
            if field not in profile
        ]

        if missing:
            raise ADProfileLookupError(
                "The corporate directory profile is incomplete."
            )

        if any(
            not isinstance(profile[field], str)
            for field in self.REQUIRED_FIELDS
        ):
            raise ADProfileLookupError(
                "The corporate directory profile contains invalid fields."
            )

        returned_email = self._normalize_email(profile["email"])

        if returned_email != normalized_email:
            raise ADProfileLookupError(
                "The corporate directory email does not match the request."
            )

        return {field: profile[field] for field in self.REQUIRED_FIELDS}

    def close(self) -> None:
        """Close the HTTP client when this service owns it."""

        if self._owns_client:
            self._client.close()

    @staticmethod
    def _normalize_email(email: str) -> str:
        return email.strip().lower()
