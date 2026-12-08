import json
import pytest

from shared.services import activity_logger


def test_log_activity_appends_verified_actor(tmp_path, monkeypatch):
    path = tmp_path / "activity.json"
    historical = [{
        "event_id": "historical-event",
        "user": "USR_EXISTING",
        "event_type": "historical",
    }]
    path.write_text(json.dumps(historical), encoding="utf-8")

    monkeypatch.setattr(activity_logger, "ACTIVITY_LOG_PATH", str(path))

    activity_logger.log_activity(
        event_type="user_signed_in",
        entity_type="user",
        entity_id="USR_TEST",
        message="User signed in",
        actor_user_id="USR_TEST",
    )

    records = json.loads(path.read_text(encoding="utf-8"))
    assert len(records) == 2
    assert records[0] == historical[0]
    assert records[1]["user"] == "USR_TEST"


def test_log_activity_uses_system_actor_without_session(tmp_path, monkeypatch):
    path = tmp_path / "activity.json"
    path.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(activity_logger, "ACTIVITY_LOG_PATH", str(path))

    class FakeUserContextService:
        def get_current_user(self):
            return None

    monkeypatch.setattr(
        activity_logger, "UserContextService", FakeUserContextService
    )

    activity_logger.log_activity(
        event_type="system_event",
        entity_type="system",
        entity_id="test",
        message="System event",
    )

    records = json.loads(path.read_text(encoding="utf-8"))
    assert records[0]["user"] == activity_logger.SYSTEM_USER_ID


def test_corrupted_activity_log_is_not_reset(tmp_path, monkeypatch):
    path = tmp_path / "activity.json"
    original = "{ invalid json"
    path.write_text(original, encoding="utf-8")
    monkeypatch.setattr(activity_logger, "ACTIVITY_LOG_PATH", str(path))

    with pytest.raises(RuntimeError, match="corrupted"):
        activity_logger.log_activity(
            event_type="test",
            entity_type="test",
            entity_id="test",
            message="test",
            actor_user_id="USR_TEST",
        )

    assert path.read_text(encoding="utf-8") == original
