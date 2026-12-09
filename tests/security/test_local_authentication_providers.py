"""
Local Authentication Provider Tests
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Validates the local authentication and email delivery implementations used during development.

Responsibilities:
-----------------
- Verify local directory profile resolution
- Verify console-based magic-link delivery
"""

from shared.config.constants import APP_NAME, ORG_NAME

from shared.security.console_email_delivery_service import (
    ConsoleEmailDeliveryService,
)
from shared.security.local_ad_profile_service import LocalADProfileService


def test_local_profile_contains_all_required_fields():
    profile = LocalADProfileService().get_user_profile(
        "ranjoy.sen@collins.com"
    )

    assert profile == {
        "userId": profile["userId"],
        "firstName": "Ranjoy",
        "lastName": "Sen",
        "fullName": "Ranjoy Sen",
        "designation": "Development User",
        "department": "Digital Technology",
        "email": "ranjoy.sen@collins.com",
        "country": "Development",
        "company": f"{ORG_NAME} Development",
        "manager": "Local Development Administrator",
    }

    assert profile["userId"].startswith("DEV-")


def test_local_profile_is_deterministic():
    service = LocalADProfileService()

    first = service.get_user_profile("ranjoy.sen@collins.com")
    second = service.get_user_profile("RANJOY.SEN@COLLINS.COM")

    assert first == second


def test_local_profile_rejects_invalid_email():
    import pytest

    with pytest.raises(ValueError, match="valid email"):
        LocalADProfileService().get_user_profile("invalid-email")


def test_local_profile_rejects_username_without_name_parts():
    import pytest

    with pytest.raises(ValueError, match="valid email username"):
        LocalADProfileService().get_user_profile("...@collins.com")


def test_console_delivery_displays_magic_link(capsys):
    service = ConsoleEmailDeliveryService()

    service.send_magic_link(
        "ranjoy.sen@collins.com",
        "http://localhost:8501/?magic_token=test-token",
    )

    output = capsys.readouterr().out

    assert "ranjoy.sen@collins.com" in output
    assert "http://localhost:8501/?magic_token=test-token" in output
    assert f"{APP_NAME.upper()} DEVELOPMENT SIGN-IN" in output
