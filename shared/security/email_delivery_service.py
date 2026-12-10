"""SMTP delivery of passwordless authentication emails."""

import json
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from typing import Callable

from shared.config.constants import APP_NAME, APP_DESCRIPTION, COPYRIGHT_TEXT, ORG_NAME
from shared.security.email_template_service import EmailTemplateService


class EmailDeliveryService:
    """Send secure sign-in links through the configured SMTP relay."""

    def __init__(
        self,
        config_path: str | Path | None = None,
        template_service: EmailTemplateService | None = None,
        smtp_factory: Callable | None = None,
    ) -> None:
        if config_path is None:
            config_path = (
                Path(__file__).resolve().parents[2] / "config" / "auth" / "email.json"
            )

        with Path(config_path).open("r", encoding="utf-8") as file:
            configuration = json.load(file)

        self._smtp = configuration["smtp"]
        self._expiration_minutes = int(
            configuration["magic_link"]["expiration_minutes"]
        )
        self._template_service = template_service or EmailTemplateService()
        self._smtp_factory = smtp_factory or smtplib.SMTP

        if self._expiration_minutes <= 0:
            raise ValueError("Magic-link expiration must be greater than zero.")

    def send_magic_link(
        self,
        recipient: str,
        verification_url: str,
    ) -> None:
        """Send a single-use sign-in link by email."""

        normalized_recipient = recipient.strip().lower()

        if normalized_recipient.count("@") != 1 or not verification_url.strip():
            raise ValueError("A valid recipient and verification URL are required.")

        host = self._smtp.get("host", "").strip()
        sender = self._smtp.get("sender", "").strip()
        port = int(self._smtp.get("port", 25))
        timeout = int(self._smtp.get("timeout_seconds", 15))
        use_starttls = bool(self._smtp.get("use_starttls", False))

        username = os.environ.get(
            "AUTH_SMTP_USERNAME",
            self._smtp.get("username", ""),
        ).strip()

        password = os.environ.get("AUTH_SMTP_PASSWORD", "")

        if not host or not sender:
            raise RuntimeError("SMTP host and sender must be configured.")

        if username and not password:
            raise RuntimeError(
                "AUTH_SMTP_PASSWORD is required when SMTP " "authentication is enabled."
            )

        context = {
            "APP_NAME": APP_NAME,
            "APP_DESCRIPTION": APP_DESCRIPTION,
            "COPYRIGHT_TEXT": COPYRIGHT_TEXT,
            "MAGIC_LINK": verification_url,
            "EXPIRATION_MINUTES": self._expiration_minutes,
            "ORG_NAME": ORG_NAME,
        }

        html_body = self._template_service.render(
            "email/magic_link.html",
            context,
        )

        text_body = (
            f"You requested access to {APP_NAME}.\n\n"
            "Use the secure link below to verify your email "
            "address and sign in.\n\n"
            f"{verification_url}\n\n"
            f"This link expires in {self._expiration_minutes} minutes.\n\n"
            "If you did not request this link, ignore this email."
        )

        message = EmailMessage()
        message["Subject"] = f"Your secure {APP_NAME} sign-in link"
        message["From"] = f"{APP_NAME} <{sender}>"
        message["To"] = normalized_recipient
        message.set_content(text_body)
        message.add_alternative(html_body, subtype="html")

        html_part = message.get_payload()[-1]
        logo_directory = Path(__file__).resolve().parents[2] / "assets" / "logos"

        for filename, content_id in (
            ("app_logo.png", "nexus-logo"),
            ("org_logo.png", "collins-logo"),
        ):
            logo_path = logo_directory / filename
            with logo_path.open("rb") as logo_file:
                html_part.add_related(
                    logo_file.read(),
                    maintype="image",
                    subtype="png",
                    cid=f"<{content_id}>",
                    disposition="inline",
                    filename=filename,
                )

        with self._smtp_factory(
            host,
            port,
            timeout=timeout,
        ) as smtp:
            smtp.ehlo()

            if use_starttls:
                smtp.starttls()
                smtp.ehlo()

            if username:
                smtp.login(username, password)

            smtp.send_message(message)
