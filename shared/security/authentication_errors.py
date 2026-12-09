"""Domain errors for authentication."""


class AuthenticationError(Exception):
    """Base authentication error."""


class DomainNotAllowedError(AuthenticationError):
    """The email domain is not permitted."""


class MagicLinkInvalidError(AuthenticationError):
    """The magic link is invalid, expired or already consumed."""



class MagicLinkAlreadyUsedError(MagicLinkInvalidError):
    """The magic link was successfully consumed previously."""


class MagicLinkExpiredError(MagicLinkInvalidError):
    """The magic link expired before it was consumed."""
