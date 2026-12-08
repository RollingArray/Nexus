from datetime import datetime


class FakeCookieService:
    def __init__(self, token=None):
        self.token = token
        self.set_calls = []
        self.delete_calls = 0
        self.load_calls = 0

    def load(self):
        self.load_calls += 1

    def get_token(self):
        return self.token

    def set_token(self, token):
        self.token = token
        self.set_calls.append(token)

    def delete_token(self):
        self.token = None
        self.delete_calls += 1


def test_start_session_stores_verified_token(monkeypatch):
    import shared.services.session_service as session_module

    state = {}
    monkeypatch.setattr(
        session_module,
        "st",
        type("FakeStreamlit", (), {"session_state": state})(),
    )

    cookie = FakeCookieService()
    service = session_module.SessionService(cookie_service=cookie)

    session = service.start_session("USR_test", "signed-token")

    assert session.user_id == "USR_test"
    assert state[service.ACCESS_TOKEN_KEY] == "signed-token"
    assert service.has_session()
    assert cookie.set_calls == ["signed-token"]


def test_restore_session_does_not_reissue_cookie(monkeypatch):
    import shared.services.session_service as session_module

    state = {}
    monkeypatch.setattr(
        session_module,
        "st",
        type("FakeStreamlit", (), {"session_state": state})(),
    )

    cookie = FakeCookieService("signed-token")
    service = session_module.SessionService(cookie_service=cookie)

    session = service.restore_session("USR_test", "signed-token")

    assert session.user_id == "USR_test"
    assert service.has_session()
    assert cookie.set_calls == []


def test_end_session_clears_state_and_deletes_cookie(monkeypatch):
    import shared.services.session_service as session_module

    state = {
        "current_session": object(),
        "auth_access_token": "signed-token",
        "current_user": object(),
    }
    monkeypatch.setattr(
        session_module,
        "st",
        type("FakeStreamlit", (), {"session_state": state})(),
    )

    cookie = FakeCookieService("signed-token")
    service = session_module.SessionService(cookie_service=cookie)
    service.end_session()

    assert not state
    assert not service.has_session()
    assert cookie.token is None
    assert cookie.delete_calls == 1


def test_persistent_token_is_read_from_cookie(monkeypatch):
    import shared.services.session_service as session_module

    state = {}
    monkeypatch.setattr(
        session_module,
        "st",
        type("FakeStreamlit", (), {"session_state": state})(),
    )

    cookie = FakeCookieService("browser-token")
    service = session_module.SessionService(cookie_service=cookie)

    assert service.get_persistent_access_token() == "browser-token"


def test_update_last_activity_updates_session(monkeypatch):
    import shared.services.session_service as session_module

    state = {}
    monkeypatch.setattr(
        session_module,
        "st",
        type("FakeStreamlit", (), {"session_state": state})(),
    )

    service = session_module.SessionService(
        cookie_service=FakeCookieService()
    )
    session = service.start_session("USR_test", "signed-token")
    previous = session.last_activity_on

    service.update_last_activity()

    assert session.last_activity_on >= previous
