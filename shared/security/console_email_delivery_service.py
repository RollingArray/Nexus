"""
Console Email Delivery Service
-------

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides console-based magic-link delivery for local development.

Responsibilities:
-----------------
- Implement the email delivery interface for development
- Display generated sign-in links in the development console
"""

from shared.config.constants import APP_NAME


class ConsoleEmailDeliveryService:
    """Print sign-in links locally instead of sending corporate email."""

    def send_magic_link(
        self,
        recipient: str,
        verification_url: str,
    ) -> None:
        """Display the generated magic link in the development terminal."""

        normalized_recipient = recipient.strip().lower()

        if normalized_recipient.count("@") != 1:
            raise ValueError("A valid recipient is required.")

        if not verification_url or not verification_url.strip():
            raise ValueError("A valid verification URL is required.")

        print()
        print("=" * 72)
        print(f"{APP_NAME.upper()} DEVELOPMENT SIGN-IN")
        print("=" * 72)
        print(f"Recipient: {normalized_recipient}")
        print(f"Magic link: {verification_url}")
        print("=" * 72)
        print()
