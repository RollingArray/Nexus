from shared.security.email_template_service import EmailTemplateService

from shared.config.constants import APP_NAME


def test_renders_magic_link_template():
    service = EmailTemplateService()

    html = service.render(
        "email/magic_link.html",
        {
            "APP_NAME": APP_NAME,
            "MAGIC_LINK": "https://example.test/verify?token=abc",
            "EXPIRATION_MINUTES": 5,
        },
    )

    assert APP_NAME in html
    assert "https://example.test/verify?token=abc" in html
    assert "5 minutes" in html


def test_template_escapes_html_values():
    service = EmailTemplateService()

    html = service.render(
        "email/magic_link.html",
        {
            "APP_NAME": "<script>alert(1)</script>",
            "MAGIC_LINK": "https://example.test/verify",
            "EXPIRATION_MINUTES": 5,
        },
    )

    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;" in html
