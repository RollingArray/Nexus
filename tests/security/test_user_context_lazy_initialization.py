from shared.services import user_context_service


def test_login_without_session_does_not_initialize_jwt_service(monkeypatch):
    class FakeSessionService:
        def get_current_session(self):
            return None

        def get_access_token(self):
            return None

        def end_session(self):
            pass

    def unexpected_token_service():
        raise AssertionError(
            "JWT service should not initialize without an active session."
        )

    monkeypatch.setattr(
        user_context_service, "SessionService", FakeSessionService
    )
    monkeypatch.setattr(
        user_context_service, "get_token_service", unexpected_token_service
    )

    service = user_context_service.UserContextService()
    assert service.resolve_current_user() is None
