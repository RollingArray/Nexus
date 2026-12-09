from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

from shared.security.magic_link_store import (
    MagicLinkRecord,
    MagicLinkStore,
)


def test_create_and_retrieve_magic_link():
    store = MagicLinkStore(expiration_minutes=5)

    token = store.create("Person@Collins.com")

    assert token
    assert store.get_email(token) == "person@collins.com"


def test_token_is_single_use():
    store = MagicLinkStore(expiration_minutes=5)

    token = store.create("person@collins.com")

    assert store.consume(token) == "person@collins.com"
    assert store.consume(token) is None
    assert store.get_email(token) is None


def test_token_can_be_revoked():
    store = MagicLinkStore(expiration_minutes=5)

    token = store.create("person@collins.com")
    store.revoke(token)

    assert store.get_email(token) is None
    assert store.consume(token) is None


def test_expired_token_is_rejected():
    store = MagicLinkStore(expiration_minutes=5)
    token = store.create("person@collins.com")
    token_hash = store._hash_token(token)

    store._records[token_hash] = MagicLinkRecord(
        email="person@collins.com",
        expires_at=datetime.now(timezone.utc) - timedelta(seconds=1),
    )

    assert store.get_email(token) is None
    assert store.consume(token) is None


def test_invalid_email_is_rejected():
    store = MagicLinkStore(expiration_minutes=5)

    try:
        store.create("not-an-email")
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid email should be rejected.")


def test_raw_token_is_not_stored():
    store = MagicLinkStore(expiration_minutes=5)

    token = store.create("person@collins.com")

    assert token not in store._records
    assert store._hash_token(token) in store._records


def test_concurrent_consumption_succeeds_exactly_once():
    store = MagicLinkStore(expiration_minutes=5)
    token = store.create("person@collins.com")

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(
            executor.map(lambda _: store.consume(token), range(10))
        )

    successful = [
        result for result in results
        if result == "person@collins.com"
    ]

    assert len(successful) == 1


def test_rejects_non_positive_expiration():
    try:
        MagicLinkStore(expiration_minutes=0)
    except ValueError:
        pass
    else:
        raise AssertionError("Non-positive expiration should be rejected.")



def test_consumed_token_is_identified_as_used():
    store = MagicLinkStore(expiration_minutes=5)
    token = store.create("person@collins.com")

    assert store.get_status(token) == "active"
    assert store.consume(token) == "person@collins.com"
    assert store.get_status(token) == "used"


def test_expired_token_is_identified_as_expired():
    store = MagicLinkStore(expiration_minutes=5)
    token = store.create("person@collins.com")
    token_hash = store._hash_token(token)

    store._records[token_hash] = MagicLinkRecord(
        email="person@collins.com",
        expires_at=datetime.now(timezone.utc) - timedelta(seconds=1),
    )

    assert store.get_status(token) == "expired"


def test_unknown_token_is_identified_as_invalid():
    store = MagicLinkStore(expiration_minutes=5)

    assert store.get_status("unknown-token") == "invalid"
