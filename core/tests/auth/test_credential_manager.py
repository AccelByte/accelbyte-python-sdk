# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import unittest.mock
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock
from accelbyte_sdk.core.auth.default_credential_manager import DefaultCredentialManager
from accelbyte_sdk.core.auth.errors import RefreshTokenRejected
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler
from accelbyte_sdk.core.types.token_data import TokenData, StoredTokenData
from accelbyte_sdk.core.auth.token_cipher import encode_refresh_token

DEVICE_ID = "test-device-1"


class FixedDeviceId:
    def get_device_id(self) -> str:
        return DEVICE_ID
from accelbyte_sdk.core.types.enums import ErrorKind


def make_token(expires_in: int = 3600, refresh_token: str | None = "refresh123") -> TokenData:
    return TokenData(
        access_token="access123",
        expires_in=expires_in,
        issued_at=datetime.now(timezone.utc),
        refresh_token=refresh_token,
    )


def make_manager(storage=None) -> DefaultCredentialManager:
    return DefaultCredentialManager(
        token_storage=storage or NoOpTokenStorage(),
        scheduler=DefaultScheduler(),
        debugger=NoOpDebugger(),
        device_id_provider=FixedDeviceId(),
    )


# ---------------------------------------------------------------------------
# Basic token lifecycle
# ---------------------------------------------------------------------------

async def test_get_valid_token_no_token_no_refresh_fn():
    mgr = make_manager()
    result = await mgr.get_valid_token()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.AUTH_ERROR


async def test_store_token_then_get_valid():
    mgr = make_manager()
    await mgr.store_token(make_token())
    result = await mgr.get_valid_token()
    assert result.is_ok()
    assert result.ok == "access123"


async def test_clear_token_invalidates():
    mgr = make_manager()
    await mgr.store_token(make_token())
    await mgr.clear_token()
    result = await mgr.get_valid_token()
    assert result.is_err()


async def test_set_refresh_fn_called_when_expired():
    mgr = make_manager()
    new_token = make_token()
    new_token.access_token = "refreshed_token"
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)
    old = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc), refresh_token=None)
    await mgr.store_token(old)
    result = await mgr.get_valid_token()
    assert result.is_ok()
    assert result.ok == "refreshed_token"
    # No in-memory refresh token, so None is passed
    refresh_fn.assert_called_once_with(None)


async def test_get_valid_token_passes_in_memory_refresh_token_to_refresh_fn():
    mgr = make_manager()
    new_token = make_token()
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)
    # Expired token that carries a refresh_token
    old = TokenData(
        access_token="old", expires_in=1,
        issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc),
        refresh_token="live_rt",
    )
    await mgr.store_token(old)
    result = await mgr.get_valid_token()
    assert result.is_ok()
    # Must pass the in-memory refresh token, not None
    refresh_fn.assert_called_once_with("live_rt")


async def test_token_listener_notified_on_store():
    mgr = make_manager()
    received = []
    mgr.add_token_listener("test", lambda t: received.append(t))
    await mgr.store_token(make_token())
    assert len(received) == 1
    assert received[0].access_token == "access123"


async def test_token_listener_notified_on_clear():
    mgr = make_manager()
    received = []
    mgr.add_token_listener("test", lambda t: received.append(t))
    await mgr.store_token(make_token())
    await mgr.clear_token()
    assert received[-1] is None


async def test_remove_token_listener():
    mgr = make_manager()
    received = []
    mgr.add_token_listener("test", lambda t: received.append(t))
    mgr.remove_token_listener("test")
    await mgr.store_token(make_token())
    assert received == []


async def test_on_bearer_rejected_triggers_refresh():
    mgr = make_manager()
    old = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    await mgr.store_token(old)
    new_token = make_token()
    new_token.access_token = "after_401"
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)
    await mgr.on_bearer_rejected(rejected_token="old")
    result = await mgr.get_valid_token()
    assert result.ok == "after_401"


async def test_on_bearer_rejected_refreshes_revoked_but_locally_valid_token():
    # Token is locally valid (within 80% window) but server revoked it.
    # on_bearer_rejected must force a refresh regardless of local validity.
    mgr = make_manager()
    valid_looking = make_token(expires_in=3600)
    valid_looking.access_token = "revoked_token"
    await mgr.store_token(valid_looking)
    assert mgr._is_valid()  # confirm the guard would have blocked the old impl

    new_token = make_token()
    new_token.access_token = "fresh_after_revoke"
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)

    await mgr.on_bearer_rejected(rejected_token="revoked_token")
    refresh_fn.assert_called_once()
    result = await mgr.get_valid_token()
    assert result.ok == "fresh_after_revoke"


async def test_on_bearer_rejected_skips_refresh_when_token_already_rotated():
    # Two concurrent 401s for the same dead token — second caller should skip
    # refresh because first already rotated it.
    mgr = make_manager()
    old = TokenData(access_token="dead", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    await mgr.store_token(old)
    new_token = make_token()
    new_token.access_token = "rotated"
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)

    # Simulate first caller already refreshed — current token is now different.
    await mgr.store_token(new_token)

    # Second caller reports the OLD rejected token.
    await mgr.on_bearer_rejected(rejected_token="dead")
    # refresh_fn must not fire again — token already rotated.
    refresh_fn.assert_not_called()


# ---------------------------------------------------------------------------
# Concurrency — refresh_fn called exactly once under concurrent callers
# ---------------------------------------------------------------------------

async def test_concurrent_get_valid_token_deduplicates_refresh():
    mgr = make_manager()
    call_count = 0

    async def slow_refresh(_refresh_token):
        nonlocal call_count
        call_count += 1
        await asyncio.sleep(0.05)
        return make_token()

    mgr.set_refresh_fn(slow_refresh)
    results = await asyncio.gather(mgr.get_valid_token(), mgr.get_valid_token())
    assert all(r.is_ok() for r in results)
    assert call_count == 1


# ---------------------------------------------------------------------------
# Proactive refresh fires and stores new token
# ---------------------------------------------------------------------------

async def test_proactive_refresh_stores_new_token():
    mgr = make_manager()
    new_token = make_token()
    new_token.access_token = "proactive_token"
    refresh_fn = AsyncMock(return_value=new_token)
    mgr.set_refresh_fn(refresh_fn)
    expired = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._token = expired
    mgr._refresh_handle = None
    await mgr._proactive_refresh()
    assert mgr._token.access_token == "proactive_token"
    # expired token has no refresh_token field set (default None)
    refresh_fn.assert_called_once_with(None)


async def test_proactive_refresh_skips_when_token_still_valid():
    mgr = make_manager()
    refresh_fn = AsyncMock(return_value=make_token())
    mgr.set_refresh_fn(refresh_fn)
    await mgr.store_token(make_token(expires_in=3600))
    if mgr._refresh_handle is not None:
        mgr._refresh_handle.cancel()
        mgr._refresh_handle = None
    await mgr._proactive_refresh()
    refresh_fn.assert_not_called()


# ---------------------------------------------------------------------------
# Backoff retry and exhaustion
# ---------------------------------------------------------------------------

async def test_proactive_refresh_retries_on_failure_then_succeeds():
    mgr = make_manager()
    call_count = 0
    good_token = make_token()
    good_token.access_token = "eventually_good"

    async def flaky(_rt):
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise RuntimeError("transient")
        return good_token

    mgr.set_refresh_fn(flaky)
    expired = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._token = expired
    mgr._refresh_handle = None

    sleep_calls = []
    async def fast_sleep(delay):
        sleep_calls.append(delay)

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    assert call_count == 3
    assert mgr._token.access_token == "eventually_good"
    assert len(sleep_calls) == 2


async def test_proactive_refresh_makes_first_try_plus_max_retries_attempts():
    # token_refresh_max_retries = retries after the first try: 1 + 10 attempts by default.
    mgr = make_manager()
    assert mgr._BACKOFF_MAX_RETRIES == 10
    mgr.set_refresh_fn(AsyncMock(side_effect=RuntimeError("always fails")))
    mgr._token = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._refresh_handle = None

    sleep_calls = []

    async def fast_sleep(delay):
        sleep_calls.append(delay)

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    assert mgr._refresh_fn.await_count == 11
    # One wait between each pair of attempts; none after the last failed attempt.
    assert len(sleep_calls) == 10
    assert sleep_calls[0] == 30.0 and sleep_calls[1] == 60.0


async def test_proactive_refresh_zero_retries_means_a_single_attempt():
    mgr = make_manager()
    mgr._BACKOFF_MAX_RETRIES = 0
    mgr.set_refresh_fn(AsyncMock(side_effect=RuntimeError("always fails")))
    mgr._token = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._refresh_handle = None

    sleep_calls = []

    async def fast_sleep(delay):
        sleep_calls.append(delay)

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    assert mgr._refresh_fn.await_count == 1
    assert sleep_calls == []
    assert mgr._token is None


async def test_proactive_refresh_exhaustion_clears_token_and_notifies_listeners():
    mgr = make_manager()
    mgr.set_refresh_fn(AsyncMock(side_effect=RuntimeError("always fails")))
    expired = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._token = expired
    mgr._refresh_handle = None

    received = []
    mgr.add_token_listener("watcher", lambda t: received.append(t))

    async def fast_sleep(_):
        pass

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    assert None in received
    assert mgr._token is None
    assert mgr._refresh_cooldown_until is not None


async def test_proactive_refresh_exhaustion_does_not_clobber_concurrently_refreshed_token():
    mgr = make_manager()
    valid_token = make_token(expires_in=3600)
    call_count = 0

    async def fail_then_store_via_interactive(_rt):
        nonlocal call_count
        call_count += 1
        if call_count < mgr._BACKOFF_MAX_RETRIES:
            raise RuntimeError("outage")
        # Simulate an interactive caller storing a valid token just before exhaustion cleanup.
        await mgr.store_token(valid_token)
        raise RuntimeError("outage again")

    mgr.set_refresh_fn(fail_then_store_via_interactive)
    expired = TokenData(access_token="old", expires_in=1, issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc))
    mgr._token = expired
    mgr._refresh_handle = None

    received = []
    mgr.add_token_listener("watcher", lambda t: received.append(t))

    async def fast_sleep(_):
        pass

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    # The valid token stored mid-loop must survive — exhaustion cleanup must not clobber it.
    assert mgr._token is valid_token
    assert mgr._refresh_cooldown_until is None
    assert None not in received


async def test_get_valid_token_returns_failure_during_cooldown():
    mgr = make_manager()
    mgr._refresh_cooldown_until = datetime.now(timezone.utc) + timedelta(hours=1)
    result = await mgr.get_valid_token()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.AUTH_ERROR


async def test_store_token_clears_cooldown():
    mgr = make_manager()
    mgr._refresh_cooldown_until = datetime.now(timezone.utc) + timedelta(hours=1)
    await mgr.store_token(make_token())
    assert mgr._refresh_cooldown_until is None


async def test_store_token_storage_failure_does_not_fail_token_state():
    """A flaky storage backend must not make store_token appear to fail."""
    class BrokenStorage(NoOpTokenStorage):
        async def save(self, key, data):
            raise OSError("disk full")

    mgr = make_manager(storage=BrokenStorage())
    token = make_token()
    # Should not raise — storage failure is logged, not propagated
    await mgr.store_token(token)
    # In-memory token must still be set and valid
    assert mgr._token is token
    result = await mgr.get_valid_token()
    assert result.is_ok()
    assert result.ok == "access123"


async def test_store_token_proactive_refresh_scheduled_even_on_storage_failure():
    """Proactive refresh handle must be scheduled regardless of storage outcome."""
    class BrokenStorage(NoOpTokenStorage):
        async def save(self, key, data):
            raise OSError("disk full")

    mgr = make_manager(storage=BrokenStorage())
    await mgr.store_token(make_token(expires_in=3600))
    assert mgr._refresh_handle is not None


async def test_raising_listener_does_not_prevent_remaining_listeners_from_firing():
    mgr = make_manager()
    calls = []
    mgr.add_token_listener("bad", lambda t: (_ for _ in ()).throw(RuntimeError("boom")))
    mgr.add_token_listener("good", lambda t: calls.append(t))
    # Should not raise
    await mgr.store_token(make_token())
    assert len(calls) == 1


async def test_raising_listener_does_not_affect_token_state():
    mgr = make_manager()
    mgr.add_token_listener("bad", lambda t: (_ for _ in ()).throw(RuntimeError("boom")))
    token = make_token()
    await mgr.store_token(token)
    assert mgr._token is token
    result = await mgr.get_valid_token()
    assert result.is_ok()


# ---------------------------------------------------------------------------
# refresh_expires_in fallback uses conservative default, not access TTL
# ---------------------------------------------------------------------------

async def test_store_token_uses_default_refresh_ttl_when_refresh_expires_in_absent():
    storage = DictTokenStorage()
    mgr = make_manager(storage=storage)
    token = TokenData(
        access_token="a",
        expires_in=300,  # 5 min access token
        issued_at=datetime.now(timezone.utc),
        refresh_token="rt",
        refresh_expires_in=None,
    )
    await mgr.store_token(token)
    stored = await storage.load("refresh_token")
    assert stored is not None
    # Stored expiry must be much longer than the access token TTL (300s)
    remaining = (stored.expires_at - datetime.now(timezone.utc)).total_seconds()
    assert remaining > 86400  # at least 1 day


# ---------------------------------------------------------------------------
# restore() — cross-run persistence round-trip
# ---------------------------------------------------------------------------

class DictTokenStorage(NoOpTokenStorage):
    def __init__(self):
        self._store: dict = {}

    async def save(self, key: str, data: StoredTokenData) -> None:
        self._store[key] = data

    async def load(self, key: str) -> StoredTokenData | None:
        return self._store.get(key)

    async def delete(self, key: str) -> None:
        self._store.pop(key, None)


async def test_restore_passes_stored_refresh_token_to_refresh_fn():
    storage = DictTokenStorage()
    future_expiry = datetime.now(timezone.utc) + timedelta(hours=1)
    await storage.save("refresh_token", StoredTokenData(encoded_refresh_token=encode_refresh_token("stored_rt", DEVICE_ID), expires_at=future_expiry))

    mgr = DefaultCredentialManager(
        token_storage=storage,
        scheduler=DefaultScheduler(),
        debugger=NoOpDebugger(),
        device_id_provider=FixedDeviceId(),
    )
    fresh_token = make_token()
    fresh_token.access_token = "restored_access"
    refresh_fn = AsyncMock(return_value=fresh_token)
    mgr.set_refresh_fn(refresh_fn)

    await mgr.restore()

    # refresh_fn must have been called with the exact stored refresh token string
    refresh_fn.assert_called_once_with("stored_rt")
    result = await mgr.get_valid_token()
    assert result.is_ok()
    assert result.ok == "restored_access"


async def test_restore_noop_when_storage_empty():
    mgr = make_manager()
    refresh_fn = AsyncMock(return_value=make_token())
    mgr.set_refresh_fn(refresh_fn)
    await mgr.restore()
    refresh_fn.assert_not_called()
    assert mgr._token is None


async def test_concurrent_store_token_serialized():
    mgr = make_manager()
    schedule_calls = []
    original_schedule = mgr._scheduler.schedule_once

    def counting_schedule(delay, fn):
        schedule_calls.append(delay)
        return original_schedule(delay, fn)

    mgr._scheduler.schedule_once = counting_schedule
    await asyncio.gather(*[mgr.store_token(make_token()) for _ in range(20)])
    assert len(schedule_calls) == 20
    assert mgr._token is not None


async def test_listener_self_removing_during_notification_does_not_raise():
    mgr = make_manager()

    def self_removing(token):
        mgr.remove_token_listener("self")

    mgr.add_token_listener("self", self_removing)
    await mgr.store_token(make_token())


# ---------------------------------------------------------------------------
# close() behaviour
# ---------------------------------------------------------------------------

async def test_close_cancels_pending_refresh_handle():
    mgr = make_manager()
    refresh_fn = AsyncMock(return_value=make_token())
    mgr.set_refresh_fn(refresh_fn)
    # store_token schedules a proactive refresh
    await mgr.store_token(make_token(expires_in=10))
    assert mgr._refresh_handle is not None
    await mgr.close()
    assert mgr._refresh_handle is None


async def test_close_cancels_inflight_proactive_refresh():
    """close() must stop a _proactive_refresh task that is already running
    (i.e. _refresh_handle was already cleared at the start of the loop)."""
    mgr = make_manager()
    call_count = 0
    entered = asyncio.Event()

    async def always_fail(refresh_token):
        nonlocal call_count
        call_count += 1
        entered.set()
        raise RuntimeError("simulated IAM error")

    mgr.set_refresh_fn(always_fail)
    # Very short backoff so loop enters sleep quickly.
    mgr._BACKOFF_BASE = 0.05

    # Launch _proactive_refresh directly as a task (bypassing the schedule delay).
    task = asyncio.ensure_future(mgr._proactive_refresh())
    # Wait until the first refresh attempt is in progress.
    await asyncio.wait_for(entered.wait(), timeout=2.0)
    assert mgr._refresh_task is not None, "task should have set _refresh_task"

    captured_count = call_count
    await mgr.close()

    # Task must be cancelled/done after close().
    await asyncio.sleep(0.15)
    assert mgr._refresh_task is None
    assert call_count == captured_count, "no further calls after close()"
    # Suppress CancelledError from the task reference.
    try:
        await task
    except asyncio.CancelledError:
        pass


async def test_close_idempotent_when_no_refresh_scheduled():
    mgr = make_manager()
    # Should not raise even with nothing scheduled.
    await mgr.close()
    await mgr.close()


async def test_restore_noop_when_stored_token_expired():
    storage = DictTokenStorage()
    past_expiry = datetime.now(timezone.utc) - timedelta(hours=1)
    await storage.save("refresh_token", StoredTokenData(encoded_refresh_token=encode_refresh_token("old_rt", DEVICE_ID), expires_at=past_expiry))

    mgr = DefaultCredentialManager(
        token_storage=storage,
        scheduler=DefaultScheduler(),
        debugger=NoOpDebugger(),
        device_id_provider=FixedDeviceId(),
    )
    refresh_fn = AsyncMock(return_value=make_token())
    mgr.set_refresh_fn(refresh_fn)

    await mgr.restore()
    refresh_fn.assert_not_called()
    assert await storage.load("refresh_token") is None


# ---------------------------------------------------------------------------
# RefreshTokenRejected — IAM rejected the grant (400/401); session is lost
# ---------------------------------------------------------------------------

EXPIRED_WITH_RT = dict(
    access_token="old", expires_in=1,
    issued_at=datetime(2000, 1, 1, tzinfo=timezone.utc), refresh_token="dead_rt",
)


async def make_rejecting_manager():
    storage = DictTokenStorage()
    await storage.save("refresh_token", StoredTokenData(
        encoded_refresh_token=encode_refresh_token("dead_rt", DEVICE_ID), expires_at=datetime.now(timezone.utc) + timedelta(days=1),
    ))
    mgr = make_manager(storage=storage)
    refresh_fn = AsyncMock(side_effect=RefreshTokenRejected("invalid_grant"))
    mgr.set_refresh_fn(refresh_fn)
    received = []
    mgr.add_token_listener("watcher", lambda t: received.append(t))
    return mgr, storage, refresh_fn, received


async def assert_session_lost(mgr, storage, received):
    assert mgr._token is None
    assert mgr._refresh_cooldown_until is None  # next caller may try a fresh grant at once
    assert mgr._refresh_handle is None
    assert await storage.load("refresh_token") is None
    assert received == [None]


async def test_proactive_refresh_stops_immediately_on_rejection():
    mgr, storage, refresh_fn, received = await make_rejecting_manager()
    mgr._token = TokenData(**EXPIRED_WITH_RT)

    sleep_calls = []
    async def fast_sleep(delay):
        sleep_calls.append(delay)

    with unittest.mock.patch("accelbyte_sdk.core.auth.default_credential_manager.asyncio.sleep", fast_sleep):
        await mgr._proactive_refresh()

    refresh_fn.assert_called_once_with("dead_rt")
    assert sleep_calls == []
    await assert_session_lost(mgr, storage, received)


async def test_get_valid_token_rejection_clears_session():
    mgr, storage, refresh_fn, received = await make_rejecting_manager()
    mgr._token = TokenData(**EXPIRED_WITH_RT)

    result = await mgr.get_valid_token()

    assert result.is_err()
    assert result.err.kind() == ErrorKind.AUTH_ERROR
    await assert_session_lost(mgr, storage, received)


async def test_after_rejection_next_call_attempts_fresh_grant():
    mgr, storage, refresh_fn, received = await make_rejecting_manager()
    mgr._token = TokenData(**EXPIRED_WITH_RT)
    await mgr.get_valid_token()

    fresh = make_token()
    fresh.access_token = "fresh_grant"
    refresh_fn.side_effect = None
    refresh_fn.return_value = fresh

    result = await mgr.get_valid_token()
    assert result.ok == "fresh_grant"
    assert refresh_fn.call_args_list[-1] == unittest.mock.call(None)


async def test_on_bearer_rejected_rejection_clears_session():
    mgr, storage, refresh_fn, received = await make_rejecting_manager()
    mgr._token = TokenData(**EXPIRED_WITH_RT)

    await mgr.on_bearer_rejected("old")

    await assert_session_lost(mgr, storage, received)


async def test_restore_rejection_deletes_persisted_token():
    mgr, storage, refresh_fn, received = await make_rejecting_manager()

    await mgr.restore()

    refresh_fn.assert_called_once_with("dead_rt")
    await assert_session_lost(mgr, storage, received)


# ---------------------------------------------------------------------------
# clear_token vs in-flight refresh
# ---------------------------------------------------------------------------

async def test_clear_token_discards_in_flight_interactive_refresh():
    mgr = make_manager()
    started, release = asyncio.Event(), asyncio.Event()

    async def refresh_fn(_rt):
        started.set()
        await release.wait()
        return make_token()

    mgr.set_refresh_fn(refresh_fn)
    pending = asyncio.create_task(mgr.get_valid_token())
    await started.wait()
    await mgr.clear_token()
    release.set()
    result = await pending
    assert result.is_err()
    assert mgr._token is None


async def test_clear_token_stops_in_flight_proactive_refresh():
    mgr = make_manager()
    started, release = asyncio.Event(), asyncio.Event()

    async def refresh_fn(_rt):
        started.set()
        await release.wait()
        return make_token()

    mgr.set_refresh_fn(refresh_fn)
    task = asyncio.create_task(mgr._proactive_refresh())
    await started.wait()
    await mgr.clear_token()
    release.set()
    await asyncio.gather(task, return_exceptions=True)
    assert task.done()
    assert mgr._token is None
    assert mgr._refresh_handle is None


async def test_store_if_current_discards_stale_generation():
    mgr = make_manager()
    gen = mgr._generation
    await mgr.clear_token()
    assert await mgr._store_if_current(make_token(), gen) is False
    assert mgr._token is None
    assert await mgr._store_if_current(make_token(), mgr._generation) is True
    assert mgr._token is not None


async def test_load_stored_refresh_token_works_without_refresh_fn():
    storage = DictTokenStorage()
    expiry = datetime.now(timezone.utc) + timedelta(hours=1)
    await storage.save("refresh_token", StoredTokenData(encoded_refresh_token=encode_refresh_token("stored_rt", DEVICE_ID), expires_at=expiry))
    mgr = DefaultCredentialManager(
        token_storage=storage, scheduler=DefaultScheduler(), debugger=NoOpDebugger(), device_id_provider=FixedDeviceId(),
    )

    assert await mgr.load_stored_refresh_token() == "stored_rt"


async def test_load_stored_refresh_token_deletes_expired_entry():
    storage = DictTokenStorage()
    expiry = datetime.now(timezone.utc) - timedelta(hours=1)
    await storage.save("refresh_token", StoredTokenData(encoded_refresh_token=encode_refresh_token("stored_rt", DEVICE_ID), expires_at=expiry))
    mgr = DefaultCredentialManager(
        token_storage=storage, scheduler=DefaultScheduler(), debugger=NoOpDebugger(), device_id_provider=FixedDeviceId(),
    )

    assert await mgr.load_stored_refresh_token() is None
    assert await storage.load("refresh_token") is None
