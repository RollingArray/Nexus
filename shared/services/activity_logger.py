"""Concurrency-safe application activity logging."""

import json
import os
import tempfile
import uuid
from pathlib import Path

from filelock import FileLock

from shared.config.constants import ACTIVITY_LOG_PATH, SYSTEM_USER_ID
from shared.services.user_context_service import UserContextService
from shared.utils.datetime_utils import utc_timestamp


def _read_activities(path: Path) -> list:
    if not path.exists():
        raise FileNotFoundError(f"Activity log does not exist: {path}")

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"Activity log is corrupted: {path}") from exc

    if not isinstance(data, list):
        raise RuntimeError(f"Activity log must contain a JSON list: {path}")

    return data


def _atomic_write(path: Path, data: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None

    try:
        descriptor, temporary_path = tempfile.mkstemp(
            prefix=f".{path.name}.",
            suffix=".tmp",
            dir=str(path.parent),
        )

        with os.fdopen(descriptor, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temporary_path, path)
        temporary_path = None

    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.unlink(temporary_path)


def log_activity(
    event_type,
    entity_type,
    entity_id,
    message,
    metadata=None,
    user="system",
    actor_user_id=None,
):
    """Append an activity record, optionally with an explicit verified actor."""

    if actor_user_id:
        user_id = actor_user_id
    else:
        current_user = UserContextService().get_current_user()
        user_id = current_user.user_id if current_user else SYSTEM_USER_ID

    path = Path(ACTIVITY_LOG_PATH)

    with FileLock(f"{path}.lock"):
        activities = _read_activities(path)

        activities.append({
            "event_id": str(uuid.uuid4()),
            "timestamp": utc_timestamp(),
            "event_type": event_type,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "message": message,
            "user": user_id,
            "metadata": metadata or {},
        })

        _atomic_write(path, activities)
