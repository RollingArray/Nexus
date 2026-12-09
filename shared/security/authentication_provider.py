"""
Authentication Provider
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides the configured application-wide authentication services.

Responsibilities:
-----------------
- Select the authentication implementation from configuration
- Provide the authentication service
- Cache application-wide authentication service instances
"""

import os

import streamlit as st

from shared.config.constants import APP_KEY

from shared.security.ad_profile_service import ADProfileService
from shared.security.authenticated_user_repository import (
    AuthenticatedUserRepository,
)
from shared.security.authentication_settings import AuthenticationSettings
from shared.security.console_email_delivery_service import (
    ConsoleEmailDeliveryService,
)
from shared.security.email_delivery_service import EmailDeliveryService
from shared.security.local_ad_profile_service import LocalADProfileService
from shared.security.magic_link_authentication_service import (
    MagicLinkAuthenticationService,
)
from shared.security.magic_link_store import MagicLinkStore
from shared.security.token_service import TokenService


@st.cache_resource
def _authentication_components():
    """Build authentication services for the explicitly selected environment."""

    mode = os.environ.get(f"{APP_KEY.upper()}_AUTH_MODE", "enterprise").strip().lower()

    settings = AuthenticationSettings.load()
    token_service = TokenService(settings=settings)
    magic_link_store = MagicLinkStore(
        expiration_minutes=settings.magic_link_expiration_minutes
    )

    if mode == "development":
        ad_profile_service = LocalADProfileService()
        email_delivery_service = ConsoleEmailDeliveryService()
    elif mode == "enterprise":
        ad_profile_service = ADProfileService()
        email_delivery_service = EmailDeliveryService()
    else:
        raise ValueError(
            f"Invalid {APP_KEY.upper()}_AUTH_MODE. "
            "Use 'development' or 'enterprise'."
        )

    authentication_service = MagicLinkAuthenticationService(
        settings=settings,
        token_service=token_service,
        magic_link_store=magic_link_store,
        ad_profile_service=ad_profile_service,
        email_delivery_service=email_delivery_service,
        user_repository=AuthenticatedUserRepository(),
    )

    return authentication_service, token_service


def get_authentication_service():
    return _authentication_components()[0]


def get_token_service():
    return _authentication_components()[1]
