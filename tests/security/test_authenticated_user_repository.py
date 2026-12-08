import pytest
import json
from datetime import datetime

from shared.security.authenticated_user_repository import (
    AuthenticatedUserRepository,
)


def test_existing_user_id_is_preserved(tmp_path):
    path = tmp_path / "users.json"
    original = [
        {
            "user_id": "USR_EXISTING_01",
            "email": "person@collins.com",
            "display_name": "Old Name",
            "created_on": "2025-01-01T10:00:00",
            "last_login": "2025-01-02T10:00:00",
        },
        {
            "user_id": "USR_001",
            "email": None,
            "display_name": "SYSTEM",
            "created_on": "2025-01-01T10:00:00",
            "last_login": "2025-01-01T10:00:00",
        },
    ]
    path.write_text(json.dumps(original), encoding="utf-8")

    repository = AuthenticatedUserRepository(path)
    user = repository.find_or_create_verified_user(
        "Person@Collins.com",
        "Verified Name",
    )

    records = json.loads(path.read_text(encoding="utf-8"))

    assert user.user_id == "USR_EXISTING_01"
    assert user.display_name == "Verified Name"
    assert len(records) == 2
    assert records[0]["user_id"] == "USR_EXISTING_01"
    assert records[0]["created_on"] == "2025-01-01T10:00:00"
    assert records[0]["display_name"] == "Verified Name"


def test_new_verified_user_is_created(tmp_path):
    path = tmp_path / "users.json"
    path.write_text(
        json.dumps([
            {
                "user_id": "USR_001",
                "email": None,
                "display_name": "SYSTEM",
                "created_on": "2025-01-01T10:00:00",
                "last_login": "2025-01-01T10:00:00",
            }
        ]),
        encoding="utf-8",
    )

    repository = AuthenticatedUserRepository(path)
    user = repository.find_or_create_verified_user(
        "new.person@collins.com",
        "New Person",
    )

    records = json.loads(path.read_text(encoding="utf-8"))

    assert user.email == "new.person@collins.com"
    assert user.user_id.startswith("USR_")
    assert len(records) == 2
    assert records[0]["user_id"] == "USR_001"


def test_invalid_json_is_not_overwritten(tmp_path):
    path = tmp_path / "users.json"
    original = "{invalid-json"
    path.write_text(original, encoding="utf-8")

    repository = AuthenticatedUserRepository(path)

    try:
        repository.find_or_create_verified_user(
            "person@collins.com",
            "Person",
        )
    except RuntimeError:
        pass
    else:
        raise AssertionError("Invalid JSON should stop provisioning.")

    assert path.read_text(encoding="utf-8") == original


def test_missing_repository_is_not_created(tmp_path):
    path = tmp_path / "missing-users.json"
    repository = AuthenticatedUserRepository(path)

    try:
        repository.find_or_create_verified_user(
            "person@collins.com",
            "Person",
        )
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Missing repository should not be initialized.")

    assert not path.exists()


def test_invalid_verified_identity_is_rejected(tmp_path):
    path = tmp_path / "users.json"
    path.write_text("[]", encoding="utf-8")
    repository = AuthenticatedUserRepository(path)

    for email, name in [
        ("invalid-email", "Person"),
        ("person@collins.com", ""),
    ]:
        try:
            repository.find_or_create_verified_user(email, name)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid identity should be rejected.")

    assert json.loads(path.read_text(encoding="utf-8")) == []



def sample_ad_profile(email="person@collins.com", name="Verified Name"):
    return {
        "userId": "E10936535",
        "firstName": "Ranjoy",
        "lastName": "Sen",
        "fullName": name,
        "designation": "Senior Principal AI Architect",
        "department": "IND RC India Ebiz7",
        "email": email,
        "country": "India",
        "company": "Collins Aerospace",
        "manager": "Wasi, Abdul (IND)",
    }


def test_complete_ad_profile_is_persisted(tmp_path):
    path = tmp_path / "users.json"
    path.write_text(
        json.dumps([{
            "user_id": "USR_001",
            "email": None,
            "display_name": "SYSTEM",
            "created_on": "2025-01-01T00:00:00",
            "last_login": "2025-01-01T00:00:00",
        }]),
        encoding="utf-8",
    )

    profile = sample_ad_profile()
    repository = AuthenticatedUserRepository(path)

    user = repository.find_or_create_verified_user(
        "Person@Collins.com",
        "Verified Name",
        ad_profile=profile,
    )

    records = json.loads(path.read_text(encoding="utf-8"))
    created = records[1]

    assert user.ad_profile == profile
    assert created["ad_profile"] == profile
    assert created["ad_profile"]["userId"] == "E10936535"
    assert created["email"] == "person@collins.com"


def test_existing_user_ad_profile_is_refreshed_without_changing_identity(
    tmp_path,
):
    path = tmp_path / "users.json"
    path.write_text(json.dumps([{
        "user_id": "USR_EXISTING_01",
        "email": "person@collins.com",
        "display_name": "Previous Name",
        "created_on": "2025-01-01T10:00:00",
        "last_login": "2025-01-02T10:00:00",
        "ad_profile": {"old": "profile"},
    }]), encoding="utf-8")

    profile = sample_ad_profile(name="Updated Name")
    repository = AuthenticatedUserRepository(path)

    user = repository.find_or_create_verified_user(
        "person@collins.com",
        "Updated Name",
        ad_profile=profile,
    )

    records = json.loads(path.read_text(encoding="utf-8"))
    updated = records[0]

    assert user.user_id == "USR_EXISTING_01"
    assert updated["user_id"] == "USR_EXISTING_01"
    assert updated["created_on"] == "2025-01-01T10:00:00"
    assert updated["display_name"] == "Updated Name"
    assert updated["ad_profile"] == profile


def test_ad_profile_email_mismatch_is_rejected_without_writing(tmp_path):
    path = tmp_path / "users.json"
    original = [{
        "user_id": "USR_001",
        "email": None,
        "display_name": "SYSTEM",
        "created_on": "2025-01-01T00:00:00",
        "last_login": "2025-01-01T00:00:00",
    }]
    path.write_text(json.dumps(original), encoding="utf-8")

    repository = AuthenticatedUserRepository(path)

    with pytest.raises(ValueError, match="does not match"):
        repository.find_or_create_verified_user(
            "person@collins.com",
            "Person",
            ad_profile=sample_ad_profile(email="other@collins.com"),
        )

    assert json.loads(path.read_text(encoding="utf-8")) == original


def test_legacy_user_without_ad_profile_remains_supported(tmp_path):
    path = tmp_path / "users.json"
    path.write_text(json.dumps([{
        "user_id": "USR_LEGACY",
        "email": "person@collins.com",
        "display_name": "Legacy Person",
        "created_on": "2025-01-01T00:00:00",
        "last_login": "2025-01-01T00:00:00",
    }]), encoding="utf-8")

    repository = AuthenticatedUserRepository(path)
    user = repository.find_by_email("person@collins.com")

    assert user is not None
    assert user.user_id == "USR_LEGACY"
    assert user.ad_profile is None
