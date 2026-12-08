from shared.config.constants import APP_KEY
from shared.security.browser_session_cookie import BrowserSessionCookie


class FakeCookieManager:
    def __init__(self):
        self.cookies = {}
        self.set_calls = []
        self.delete_calls = []
        self.read_calls = 0

    def get_all(self, key="get_all"):
        self.read_calls += 1
        return self.cookies

    def get(self, name):
        return self.cookies.get(name)

    def set(self, name, value, **kwargs):
        self.cookies[name] = value
        self.set_calls.append((name, value, kwargs))

    def delete(self, name, key="delete"):
        self.cookies.pop(name, None)
        self.delete_calls.append((name, key))


def test_cookie_service_reads_existing_token():
    manager = FakeCookieManager()
    manager.cookies[BrowserSessionCookie.COOKIE_NAME] = "existing-token"

    cookie = BrowserSessionCookie(
        manager=manager,
        expiration_minutes=10080,
        secure=False,
    )

    assert cookie.get_token() == "existing-token"
    assert manager.read_calls == 1


def test_cookie_service_sets_token_with_expected_policy():
    manager = FakeCookieManager()
    cookie = BrowserSessionCookie(
        manager=manager,
        expiration_minutes=10080,
        secure=True,
    )

    cookie.set_token("signed-token")

    name, value, options = manager.set_calls[0]
    assert name == BrowserSessionCookie.COOKIE_NAME
    assert value == "signed-token"
    assert options["path"] == "/"
    assert options["secure"] is True
    assert options["same_site"] == "lax"
    assert options["expires_at"] is not None


def test_cookie_service_expires_token_using_original_component_key():
    manager = FakeCookieManager()
    manager.cookies[BrowserSessionCookie.COOKIE_NAME] = "signed-token"

    cookie = BrowserSessionCookie(manager=manager)
    cookie.delete_token()

    name, value, options = manager.set_calls[0]
    assert name == BrowserSessionCookie.COOKIE_NAME
    assert value == ""
    assert options["path"] == "/"
    assert options["key"] == f"{APP_KEY}_auth_cookie_set"
    assert options["expires_at"].year == 1970
