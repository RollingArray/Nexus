import httpx
import pytest

from shared.security.ad_profile_service import (
    ADProfileLookupError,
    ADProfileService,
)


def valid_profile(email="person@collins.com"):
    return {
        "userId": "EMP001",
        "firstName": "Test",
        "lastName": "Person",
        "fullName": "Test Person",
        "designation": "Engineer",
        "department": "Digital",
        "email": email,
        "country": "India",
        "company": "Collins Aerospace",
        "manager": "Manager Person",
    }


def make_client(handler):
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_returns_valid_profile():
    client = make_client(
        lambda request: httpx.Response(
            200,
            json=valid_profile(),
        )
    )
    service = ADProfileService(client=client)

    profile = service.get_user_profile("Person@Collins.com")

    assert profile["userId"] == "EMP001"
    assert profile["email"] == "person@collins.com"
    assert profile["fullName"] == "Test Person"
    client.close()


def test_supports_data_wrapper():
    client = make_client(
        lambda request: httpx.Response(
            200,
            json={"data": valid_profile()},
        )
    )
    service = ADProfileService(client=client)

    profile = service.get_user_profile("person@collins.com")

    assert profile["userId"] == "EMP001"
    client.close()


def test_sends_normalized_email_as_query_parameter():
    captured = {}

    def handler(request):
        captured["email"] = request.url.params["email"]
        return httpx.Response(200, json=valid_profile())

    client = make_client(handler)
    service = ADProfileService(client=client)

    service.get_user_profile(" Person@COLLINS.COM ")

    assert captured["email"] == "person@collins.com"
    client.close()


def test_rejects_email_mismatch():
    client = make_client(
        lambda request: httpx.Response(
            200,
            json=valid_profile("different@collins.com"),
        )
    )
    service = ADProfileService(client=client)

    with pytest.raises(ADProfileLookupError, match="does not match"):
        service.get_user_profile("person@collins.com")

    client.close()


def test_rejects_incomplete_profile():
    client = make_client(
        lambda request: httpx.Response(
            200,
            json={"email": "person@collins.com"},
        )
    )
    service = ADProfileService(client=client)

    with pytest.raises(ADProfileLookupError, match="incomplete"):
        service.get_user_profile("person@collins.com")

    client.close()


def test_rejects_non_string_profile_fields():
    profile = valid_profile()
    profile["userId"] = 123

    client = make_client(
        lambda request: httpx.Response(200, json=profile)
    )
    service = ADProfileService(client=client)

    with pytest.raises(ADProfileLookupError, match="invalid fields"):
        service.get_user_profile("person@collins.com")

    client.close()


def test_rejects_http_failure():
    client = make_client(
        lambda request: httpx.Response(503)
    )
    service = ADProfileService(client=client)

    with pytest.raises(ADProfileLookupError):
        service.get_user_profile("person@collins.com")

    client.close()


def test_rejects_invalid_email_before_request():
    client = make_client(
        lambda request: httpx.Response(200, json=valid_profile())
    )
    service = ADProfileService(client=client)

    with pytest.raises(ValueError, match="valid email"):
        service.get_user_profile("not-an-email")

    client.close()
