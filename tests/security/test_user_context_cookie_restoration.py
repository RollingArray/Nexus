from types import SimpleNamespace

from shared.services import user_context_service


class FakeSessionService:
    def __init__(self):
        self.session = None
        self.access_token = None
        self.persistent_token = "browser-jwt"
        self.restored = False
        self.ended = False

    def get_current_session(self):
        return self.session

    def get_access_token(self):
        return self.access_token

    def get_persistent_access_token(self):
        return self.persistent_token

    def restore_session(self, user_id, access_token):
        self.restored = True
        self.session = SimpleNamespace(user_id=user_id)
        self.access_token = access_token

    def update_last_activity(self):
        pass

    def clear_session_state(self):
        self.session = None
        self.access_token = None

    def end_session(self):
        self.ended = True
        self.clear_session_state()


class FakeRepository:
    def find_by_user_id(self, user_id):
        if user_id != "USR_test":
            return None
        return SimpleNamespace(
            user_id="USR_test",
            email="test@collins.com",
            display_name="Test User",
        )


class FakeTokenService:
    def validate_access_token(self, token):
        assert token == "browser-jwt"
        return SimpleNamespace(
            user_id="USR_test",
            email="test@collins.com",
        )


def test_cookie_jwt_restores_user_context(monkeypatch):
    session = FakeSessionService()

    monkeypatch.setattr(
        user_context_service,
        "SessionService",
        lambda: session,
    )
    monkeypatch.setattr(
        user_context_service,
        "AuthenticatedUserRepository",
        FakeRepository,
    )
    monkeypatch.setattr(
        user_context_service,
        "get_token_service",
        FakeTokenService,
    )

    service = user_context_service.UserContextService()
    user = service.resolve_current_user()

    assert user is not None
    assert user.user_id == "USR_test"
    assert session.restored is True
    assert session.access_token == "browser-jwt"


def test_invalid_cookie_identity_does_not_restore_user(monkeypatch):
    session = FakeSessionService()

    class InvalidTokenService:
        def validate_access_token(self, token):
            raise ValueError("Invalid or expired token")

    monkeypatch.setattr(
        user_context_service,
        "SessionService",
        lambda: session,
    )
    monkeypatch.setattr(
        user_context_service,
        "AuthenticatedUserRepository",
        FakeRepository,
    )
    monkeypatch.setattr(
        user_context_service,
        "get_token_service",
        InvalidTokenService,
    )

    service = user_context_service.UserContextService()
    user = service.resolve_current_user()

    assert user is None
    assert session.restored is False
    assert session.ended is True
