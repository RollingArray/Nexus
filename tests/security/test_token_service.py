from datetime import datetime, timedelta, timezone

import jwt
import pytest

from shared.security.auth_user import AuthUser
from shared.security.token_service import TokenService


SECRET = "test-only-secret-that-is-at-least-32-bytes-long"


@pytest.fixture
def user():
    return AuthUser(
        user_id="USR_TEST_001",
        email="person@collins.com",
        display_name="Test Person",
    )


def test_create_and_validate_access_token(auth_settings, user):
    service = TokenService(auth_settings, SECRET)

    token = service.create_access_token(user)
    restored = service.validate_access_token(token)

    assert restored.user_id == user.user_id
    assert restored.email == user.email
    assert restored.display_name == user.display_name


def test_token_contains_expected_claims(auth_settings, user):
    service = TokenService(auth_settings, SECRET)
    token = service.create_access_token(user)

    payload = jwt.decode(
        token,
        SECRET,
        algorithms=["HS256"],
    )

    assert payload["sub"] == user.user_id
    assert payload["email"] == user.email
    assert payload["display_name"] == user.display_name
    assert "iat" in payload
    assert "exp" in payload


def test_rejects_tampered_token(auth_settings, user):
    service = TokenService(auth_settings, SECRET)
    token = service.create_access_token(user)

    # Change the first Base64URL character of the signature segment.
    # This changes meaningful signature bits, unlike changing the final
    # character, which can alter only unused Base64 padding bits.
    parts = token.split(".")
    signature = parts[2]
    replacement = "A" if signature[0] != "A" else "B"
    parts[2] = replacement + signature[1:]
    tampered = ".".join(parts)

    with pytest.raises(ValueError, match="Invalid or expired"):
        service.validate_access_token(tampered)


def test_rejects_token_signed_with_another_secret(auth_settings, user):
    service = TokenService(auth_settings, SECRET)
    other_service = TokenService(
        auth_settings,
        "another-test-secret-that-is-at-least-32-bytes",
    )

    token = service.create_access_token(user)

    with pytest.raises(ValueError, match="Invalid or expired"):
        other_service.validate_access_token(token)


def test_rejects_expired_token(auth_settings, user):
    service = TokenService(auth_settings, SECRET)

    now = datetime.now(timezone.utc)
    expired_payload = {
        "sub": user.user_id,
        "email": user.email,
        "display_name": user.display_name,
        "iat": now - timedelta(minutes=10),
        "exp": now - timedelta(minutes=5),
    }

    expired_token = jwt.encode(
        expired_payload,
        SECRET,
        algorithm="HS256",
    )

    with pytest.raises(ValueError, match="Invalid or expired"):
        service.validate_access_token(expired_token)


def test_rejects_missing_secret(auth_settings):
    with pytest.raises(RuntimeError, match="AUTH_JWT_SECRET"):
        TokenService(auth_settings, secret="")


def test_rejects_short_secret(auth_settings):
    with pytest.raises(ValueError, match="at least 32 bytes"):
        TokenService(auth_settings, secret="too-short")
