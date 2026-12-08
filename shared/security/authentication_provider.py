"""Cached application-wide authentication services."""

import streamlit as st

from shared.security.ad_profile_service import ADProfileService
from shared.security.authenticated_user_repository import AuthenticatedUserRepository
from shared.security.authentication_settings import AuthenticationSettings
from shared.security.email_delivery_service import EmailDeliveryService
from shared.security.magic_link_authentication_service import MagicLinkAuthenticationService
from shared.security.magic_link_store import MagicLinkStore
from shared.security.token_service import TokenService


@st.cache_resource
def _authentication_components():
    settings = AuthenticationSettings.load()
    token_service = TokenService(settings=settings)
    magic_link_store = MagicLinkStore(
        expiration_minutes=settings.magic_link_expiration_minutes
    )

    authentication_service = MagicLinkAuthenticationService(
        settings=settings,
        token_service=token_service,
        magic_link_store=magic_link_store,
        ad_profile_service=ADProfileService(),
        email_delivery_service=EmailDeliveryService(),
        user_repository=AuthenticatedUserRepository(),
    )

    return authentication_service, token_service


def get_authentication_service():
    return _authentication_components()[0]


def get_token_service():
    return _authentication_components()[1]
