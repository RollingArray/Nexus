from unittest.mock import Mock
from urllib.parse import parse_qs, urlsplit

import pytest

from shared.security.authenticated_user_repository import (
    AuthenticatedUserRepository,
)
from shared.security.authentication_errors import (
    DomainNotAllowedError,
    MagicLinkAlreadyUsedError,
    MagicLinkExpiredError,
    MagicLinkInvalidError,
)
from shared.security.authentication_settings import AuthenticationSettings
from shared.security.magic_link_authentication_service import (
    MagicLinkAuthenticationService,
)
from shared.security.magic_link_store import MagicLinkStore
from shared.security.token_service import TokenService


SECRET = "test-authentication-secret-with-more-than-32-bytes"


def make_service(tmp_path):
    settings = AuthenticationSettings(
        allowed_domains=("collins.com", "rtx.com", "prattwhitney.com"),
        token_algorithm="HS256",
        token_expiration_minutes=10080,
        magic_link_expiration_minutes=5,
    )

    users_path = tmp_path / "users.json"
    users_path.write_text(
        '[{"user_id":"USR_001","email":null,"display_name":"SYSTEM",'
        '"created_on":"2025-01-01T00:00:00",'
        '"last_login":"2025-01-01T00:00:00"}]',
        encoding="utf-8",
    )

    store = MagicLinkStore(5)
    token_service = TokenService(settings, SECRET)
    ad = Mock()
    email = Mock()
    repository = AuthenticatedUserRepository(users_path)

    service = MagicLinkAuthenticationService(
        settings=settings,
        token_service=token_service,
        magic_link_store=store,
        ad_profile_service=ad,
        email_delivery_service=email,
        user_repository=repository,
    )

    ad.get_user_profile.return_value = {
        "userId": "EMP001",
        "firstName": "Test",
        "lastName": "Person",
        "fullName": "Test Person",
        "designation": "Engineer",
        "department": "Digital",
        "email": "person@collins.com",
        "country": "India",
        "company": "Collins Aerospace",
        "manager": "Manager",
    }

    return service, store, token_service, ad, email, users_path


def test_request_magic_link_sends_token_in_url(tmp_path):
    service, store, _, _, email, _ = make_service(tmp_path)

    service.request_magic_link(
        "Person@Collins.com",
        "https://app.example.test/",
    )

    email.send_magic_link.assert_called_once()
    recipient, url = email.send_magic_link.call_args.args

    assert recipient == "person@collins.com"

    parsed = urlsplit(url)
    token = parse_qs(parsed.query)["magic_token"][0]

    assert store.get_email(token) == "person@collins.com"


def test_rejects_disallowed_email_domain(tmp_path):
    service, _, _, _, email, _ = make_service(tmp_path)

    with pytest.raises(DomainNotAllowedError):
        service.request_magic_link(
            "person@gmail.com",
            "https://app.example.test/",
        )

    email.send_magic_link.assert_not_called()


def test_email_failure_revokes_magic_link(tmp_path):
    service, store, _, _, email, _ = make_service(tmp_path)
    email.send_magic_link.side_effect = RuntimeError("SMTP failure")

    with pytest.raises(RuntimeError, match="SMTP failure"):
        service.request_magic_link(
            "person@collins.com",
            "https://app.example.test/",
        )

    # The store must not retain an active token after send failure.
    assert len(store) == 0


def test_successful_verification_issues_jwt_and_creates_user(tmp_path):
    service, store, token_service, ad, _, users_path = make_service(tmp_path)
    token = store.create("person@collins.com")

    session = service.verify_magic_link(token)
    restored = token_service.validate_access_token(session.access_token)

    assert session.token_type == "bearer"
    assert session.user.email == "person@collins.com"
    assert session.user.display_name == "Test Person"
    assert session.user.employee_id == "EMP001"
    assert session.user.profile == ad.get_user_profile.return_value
    assert restored.user_id == session.user.user_id
    assert store.get_email(token) is None

    import json
    records = json.loads(users_path.read_text(encoding="utf-8"))
    assert len(records) == 2
    assert records[1]["email"] == "person@collins.com"
    assert records[1]["ad_profile"] == ad.get_user_profile.return_value


def test_existing_user_id_survives_successful_verification(tmp_path):
    service, store, _, ad, _, users_path = make_service(tmp_path)

    import json
    records = json.loads(users_path.read_text(encoding="utf-8"))
    records.append({
        "user_id": "USR_HISTORICAL_123",
        "email": "person@collins.com",
        "display_name": "Previous Name",
        "created_on": "2025-01-01T00:00:00",
        "last_login": "2025-01-02T00:00:00",
    })
    users_path.write_text(json.dumps(records), encoding="utf-8")

    token = store.create("person@collins.com")
    session = service.verify_magic_link(token)

    assert session.user.user_id == "USR_HISTORICAL_123"

    records = json.loads(users_path.read_text(encoding="utf-8"))
    historical = next(
        item for item in records
        if item["user_id"] == "USR_HISTORICAL_123"
    )
    assert historical["ad_profile"] == ad.get_user_profile.return_value


def test_ad_failure_does_not_consume_token(tmp_path):
    service, store, _, ad, _, _ = make_service(tmp_path)
    ad.get_user_profile.side_effect = RuntimeError("AD unavailable")

    token = store.create("person@collins.com")

    with pytest.raises(RuntimeError, match="AD unavailable"):
        service.verify_magic_link(token)

    assert store.get_email(token) == "person@collins.com"


def test_profile_email_mismatch_does_not_consume_token(tmp_path):
    service, store, _, ad, _, _ = make_service(tmp_path)
    ad.get_user_profile.return_value["email"] = "other@collins.com"

    token = store.create("person@collins.com")

    with pytest.raises(ValueError, match="does not match"):
        service.verify_magic_link(token)

    assert store.get_email(token) == "person@collins.com"


def test_invalid_token_cannot_create_user(tmp_path):
    service, _, _, ad, _, users_path = make_service(tmp_path)

    with pytest.raises(MagicLinkInvalidError):
        service.verify_magic_link("not-a-valid-token")

    ad.get_user_profile.assert_not_called()

    import json
    records = json.loads(users_path.read_text(encoding="utf-8"))
    assert len(records) == 1



def test_reused_token_raises_already_used_error(tmp_path):
    service, store, _, _, _, _ = make_service(tmp_path)
    token = store.create("person@collins.com")

    service.verify_magic_link(token)

    with pytest.raises(MagicLinkAlreadyUsedError):
        service.verify_magic_link(token)


def test_expired_token_raises_expired_error(tmp_path):
    from datetime import datetime, timedelta, timezone
    from shared.security.magic_link_store import MagicLinkRecord

    service, store, _, ad, _, _ = make_service(tmp_path)
    token = store.create("person@collins.com")
    token_hash = store._hash_token(token)

    store._records[token_hash] = MagicLinkRecord(
        email="person@collins.com",
        expires_at=datetime.now(timezone.utc) - timedelta(seconds=1),
    )

    with pytest.raises(MagicLinkExpiredError):
        service.verify_magic_link(token)

    ad.get_user_profile.assert_not_called()
