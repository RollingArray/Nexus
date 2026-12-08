import pytest

from shared.security.authentication_settings import AuthenticationSettings


@pytest.fixture
def auth_settings():
    return AuthenticationSettings(
        allowed_domains=("collins.com", "prattwhitney.com", "rtx.com"),
        token_algorithm="HS256",
        token_expiration_minutes=10080,
        magic_link_expiration_minutes=5,
    )
