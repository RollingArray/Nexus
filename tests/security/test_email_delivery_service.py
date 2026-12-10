from email.message import EmailMessage

import pytest

from shared.security.email_delivery_service import EmailDeliveryService

from shared.config.constants import APP_NAME


class FakeSMTP:
    def __init__(self, host, port, timeout):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.message = None
        self.events = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def ehlo(self):
        self.events.append("ehlo")

    def starttls(self):
        self.events.append("starttls")

    def login(self, username, password):
        self.events.append(("login", username, password))

    def send_message(self, message):
        self.message = message
        self.events.append("send")


def write_config(tmp_path, smtp=None):
    import json

    config = {
        "smtp": smtp or {
            "host": "mail.example.test",
            "port": 25,
            "username": "",
            "sender": "forge@collins.com",
            "use_starttls": False,
            "timeout_seconds": 15,
        },
        "magic_link": {"expiration_minutes": 5},
    }

    path = tmp_path / "email.json"
    path.write_text(json.dumps(config), encoding="utf-8")
    return path


def test_sends_email_using_configured_smtp(tmp_path):
    path = write_config(tmp_path)
    captured = {}

    def smtp_factory(host, port, timeout):
        smtp = FakeSMTP(host, port, timeout)
        captured["smtp"] = smtp
        return smtp

    service = EmailDeliveryService(
        config_path=path,
        smtp_factory=smtp_factory,
    )

    service.send_magic_link(
        "Person@Collins.com",
        "https://example.test/verify?token=abc",
    )

    smtp = captured["smtp"]

    assert smtp.host == "mail.example.test"
    assert smtp.port == 25
    assert smtp.timeout == 15
    assert "send" in smtp.events
    assert isinstance(smtp.message, EmailMessage)
    assert smtp.message["To"] == "person@collins.com"
    assert APP_NAME in smtp.message["Subject"]
    plain_body = smtp.message.get_body(preferencelist=("plain",))
    assert plain_body is not None
    assert plain_body.get_content()

    html_body = smtp.message.get_body(preferencelist=("html",))
    assert html_body is not None
    assert html_body.get_content()


def test_rejects_invalid_recipient(tmp_path):
    service = EmailDeliveryService(
        config_path=write_config(tmp_path),
        smtp_factory=lambda *args, **kwargs: FakeSMTP(*args, **kwargs),
    )

    with pytest.raises(ValueError, match="recipient"):
        service.send_magic_link(
            "invalid-email",
            "https://example.test/verify",
        )


def test_rejects_missing_smtp_host(tmp_path):
    config = {
        "smtp": {
            "host": "",
            "port": 25,
            "sender": "forge@collins.com",
        },
        "magic_link": {"expiration_minutes": 5},
    }

    import json
    path = tmp_path / "email.json"
    path.write_text(json.dumps(config), encoding="utf-8")

    service = EmailDeliveryService(
        config_path=path,
        smtp_factory=lambda *args, **kwargs: FakeSMTP(*args, **kwargs),
    )

    with pytest.raises(RuntimeError, match="SMTP host"):
        service.send_magic_link(
            "person@collins.com",
            "https://example.test/verify",
        )


def test_requires_password_when_smtp_authentication_enabled(
    tmp_path,
    monkeypatch,
):
    monkeypatch.delenv("AUTH_SMTP_PASSWORD", raising=False)
    monkeypatch.setenv("AUTH_SMTP_USERNAME", "smtp-user")

    path = write_config(
        tmp_path,
        smtp={
            "host": "mail.example.test",
            "port": 25,
            "username": "",
            "sender": "forge@collins.com",
            "use_starttls": False,
            "timeout_seconds": 15,
        },
    )

    service = EmailDeliveryService(
        config_path=path,
        smtp_factory=lambda *args, **kwargs: FakeSMTP(*args, **kwargs),
    )

    with pytest.raises(RuntimeError, match="AUTH_SMTP_PASSWORD"):
        service.send_magic_link(
            "person@collins.com",
            "https://example.test/verify",
        )


def test_uses_starttls_when_configured(tmp_path):
    path = write_config(
        tmp_path,
        smtp={
            "host": "mail.example.test",
            "port": 587,
            "username": "",
            "sender": "forge@collins.com",
            "use_starttls": True,
            "timeout_seconds": 15,
        },
    )

    captured = {}

    def smtp_factory(host, port, timeout):
        smtp = FakeSMTP(host, port, timeout)
        captured["smtp"] = smtp
        return smtp

    service = EmailDeliveryService(
        config_path=path,
        smtp_factory=smtp_factory,
    )

    service.send_magic_link(
        "person@collins.com",
        "https://example.test/verify",
    )

    assert captured["smtp"].events.count("starttls") == 1
