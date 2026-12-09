"""FORGE-compatible passwordless authentication orchestration."""

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from shared.security.ad_profile_service import ADProfileService
from shared.security.auth_session import AuthSession
from shared.security.auth_user import AuthUser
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
from shared.security.email_delivery_service import EmailDeliveryService
from shared.security.magic_link_store import MagicLinkStore
from shared.security.token_service import TokenService


class MagicLinkAuthenticationService:
    """Coordinate magic-link request, AD verification and JWT issuance."""

    def __init__(
        self,
        settings: AuthenticationSettings,
        token_service: TokenService,
        magic_link_store: MagicLinkStore,
        ad_profile_service: ADProfileService,
        email_delivery_service: EmailDeliveryService,
        user_repository: AuthenticatedUserRepository,
    ) -> None:
        self._settings = settings
        self._token_service = token_service
        self._magic_link_store = magic_link_store
        self._ad_profile_service = ad_profile_service
        self._email_delivery_service = email_delivery_service
        self._user_repository = user_repository

    def request_magic_link(
        self,
        email: str,
        verification_base_url: str,
    ) -> None:
        """Validate domain and send a five-minute, single-use link."""

        normalized_email = email.strip().lower()

        if not self._settings.is_email_domain_allowed(normalized_email):
            raise DomainNotAllowedError(
                "This email domain is not permitted."
            )

        parsed = urlsplit(verification_base_url)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError("A valid verification base URL is required.")

        token = self._magic_link_store.create(normalized_email)

        query = dict(parse_qsl(parsed.query))
        query["magic_token"] = token

        verification_url = urlunsplit((
            parsed.scheme,
            parsed.netloc,
            parsed.path,
            urlencode(query),
            parsed.fragment,
        ))

        try:
            self._email_delivery_service.send_magic_link(
                normalized_email,
                verification_url,
            )
        except Exception:
            self._magic_link_store.revoke(token)
            raise

    def verify_magic_link(self, token: str) -> AuthSession:
        """Verify AD identity, consume link, preserve user ID and issue JWT."""

        status = self._magic_link_store.get_status(token)

        if status == "used":
            raise MagicLinkAlreadyUsedError(
                "This sign-in link has already been used."
            )

        if status == "expired":
            raise MagicLinkExpiredError(
                "This sign-in link has expired."
            )

        if status != "active":
            raise MagicLinkInvalidError(
                "This sign-in link is invalid."
            )

        email = self._magic_link_store.get_email(token)

        if email is None:
            status = self._magic_link_store.get_status(token)
            if status == "used":
                raise MagicLinkAlreadyUsedError(
                    "This sign-in link has already been used."
                )
            if status == "expired":
                raise MagicLinkExpiredError(
                    "This sign-in link has expired."
                )
            raise MagicLinkInvalidError(
                "This sign-in link is invalid."
            )

        # Look up AD before consuming the token. A transient AD failure
        # should allow the user to retry while the link remains valid.
        profile = self._ad_profile_service.get_user_profile(email)

        profile_email = profile.get("email", "").strip().lower()

        if profile_email != email:
            raise ValueError(
                "The corporate profile email does not match the link."
            )

        consumed_email = self._magic_link_store.consume(token)

        if consumed_email != email:
            status = self._magic_link_store.get_status(token)
            if status == "used":
                raise MagicLinkAlreadyUsedError(
                    "This sign-in link has already been used."
                )
            if status == "expired":
                raise MagicLinkExpiredError(
                    "This sign-in link has expired."
                )
            raise MagicLinkInvalidError(
                "This sign-in link is invalid."
            )

        user = self._user_repository.find_or_create_verified_user(
            email=email,
            display_name=profile["fullName"],
            ad_profile=profile,
        )

        authenticated_user = AuthUser(
            user_id=user.user_id,
            email=user.email,
            display_name=user.display_name,
            employee_id=profile["userId"],
            profile=profile,
        )

        access_token = self._token_service.create_access_token(
            authenticated_user
        )

        return AuthSession(
            access_token=access_token,
            token_type="bearer",
            user=authenticated_user,
        )
