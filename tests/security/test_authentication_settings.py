import json

import pytest

from shared.security.authentication_settings import AuthenticationSettings


def test_load_authentication_settings(tmp_path):
    config = {
        "allowed_domains": ["collins.com", "rtx.com"],
        "token": {
            "algorithm": "HS256",
            "expiration_minutes": 10080,
        },
        "magic_link": {
            "expiration_minutes": 5,
        },
    }

    path = tmp_path / "authentication.json"
    path.write_text(json.dumps(config), encoding="utf-8")

    settings = AuthenticationSettings.load(path)

    assert settings.allowed_domains == ("collins.com", "rtx.com")
    assert settings.token_algorithm == "HS256"
    assert settings.token_expiration_minutes == 10080
    assert settings.magic_link_expiration_minutes == 5


@pytest.mark.parametrize(
    "email, expected",
    [
        ("person@collins.com", True),
        ("PERSON@COLLINS.COM", True),
        ("person@rtx.com", True),
        ("person@prattwhitney.com", True),
        ("person@gmail.com", False),
        ("person@sub.collins.com", False),
        ("@collins.com", False),
        ("person@", False),
        ("person@collins.com.example.org", False),
        ("person@@collins.com", False),
        ("", False),
    ],
)
def test_email_domain_validation(auth_settings, email, expected):
    assert auth_settings.is_email_domain_allowed(email) is expected


def test_rejects_unsupported_algorithm(tmp_path):
    path = tmp_path / "authentication.json"
    path.write_text(
        json.dumps({
            "allowed_domains": ["collins.com"],
            "token": {"algorithm": "none", "expiration_minutes": 60},
            "magic_link": {"expiration_minutes": 5},
        }),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Only HS256"):
        AuthenticationSettings.load(path)


def test_rejects_non_positive_expiration(tmp_path):
    path = tmp_path / "authentication.json"
    path.write_text(
        json.dumps({
            "allowed_domains": ["collins.com"],
            "token": {"algorithm": "HS256", "expiration_minutes": 0},
            "magic_link": {"expiration_minutes": 5},
        }),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="JWT expiration"):
        AuthenticationSettings.load(path)
