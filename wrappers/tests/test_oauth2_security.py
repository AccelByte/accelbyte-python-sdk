# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""JWT validation before store_token, login serialisation, server-time sync, login queue."""

from __future__ import annotations

import asyncio
import json
import time

import httpx
import pytest
import respx

from accelbyte_sdk.core.auth.jwt_validator import JwksCache, JwtFailure, JwtValidator
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.services.iam.models import OauthmodelLoginQueueTicketResponse
from accelbyte_sdk.services.iam.oauth2 import GrantTokenResult
from accelbyte_sdk.wrappers.iam.oauth2 import OAuth2Wrapper, QueueUpdate

from .conftest import BASE
from .jwt_support import jwk, make_jwt


def validator(*keys) -> JwtValidator:
    async def fetch():
        return Result.success(list(keys))

    return JwtValidator(JwksCache(fetch))


def wrapper_with(h, **kwargs) -> OAuth2Wrapper:
    return OAuth2Wrapper(h.sdk, oauth2=h.oauth2, **kwargs)


# ── JWT validation ────────────────────────────────────────────────────────────


async def test_valid_jwt_is_stored(h):
    jwt = make_jwt()
    h.oauth2.grant_token.return_value = h.ok(h.grant_response(jwt, "rt"))
    w = wrapper_with(h, jwt_validator=validator(jwk("kid-1")))

    r = await w.login_with_password("a", "b")

    assert r.is_ok(), r.err
    assert h.creds.token.access_token == jwt


@pytest.mark.parametrize(
    "token_factory,expected",
    [
        (lambda: "not-a-jwt", JwtFailure.MALFORMED_JWT),
        (lambda: make_jwt(sign_with="kid-2"), JwtFailure.SIGNATURE_MISMATCH),
        (lambda: make_jwt(claims={"exp": time.time() - 5}), JwtFailure.TOKEN_EXPIRED),
        (lambda: make_jwt(header={"alg": "HS256", "kid": "kid-1"}), JwtFailure.ALGORITHM_MISMATCH),
    ],
)
async def test_invalid_jwt_is_rejected_and_nothing_stored(h, token_factory, expected):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response(token_factory(), "rt"))
    w = wrapper_with(h, jwt_validator=validator(jwk("kid-1")))

    r = await w.login_with_password("a", "b")

    assert r.is_err()
    assert r.err.ags_code() == expected
    assert h.creds.calls == []  # neither set_refresh_fn nor store_token ran
    assert h.creds.token is None


async def test_every_login_method_validates(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("bogus", "rt"))
    h.oauth2.grant_by_platform.return_value = h.ok(h.platform_response("bogus", "rt"))
    w = wrapper_with(h, jwt_validator=validator(jwk("kid-1")))

    results = [
        await w.login_with_password("a", "b"),
        await w.login_client(),
        await w.login_with_refresh_token("rt"),
        await w.login_with_authorization_code("code"),
        await w.login_with_platform("steam", "t"),
        await w.login_with_device_id(),
    ]

    assert all(r.is_err() and r.err.ags_code() == JwtFailure.MALFORMED_JWT for r in results)
    assert h.creds.token is None


async def test_refresh_does_not_validate(h):
    good = make_jwt()
    h.oauth2.grant_token.return_value = h.ok(h.grant_response(good, "rt"))
    w = wrapper_with(h, jwt_validator=validator(jwk("kid-1")))
    assert (await w.login_with_password("a", "b")).is_ok()

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("opaque-refreshed", "rt2"))
    refreshed = await h.creds.refresh_fn("rt")

    assert refreshed.access_token == "opaque-refreshed"


@respx.mock
async def test_default_validator_fetches_public_jwks_once(h):
    jwks = respx.get(f"{BASE}/iam/v3/oauth/jwks").mock(
        return_value=httpx.Response(200, json={"keys": [jwk("kid-1")]})
    )
    h.oauth2.grant_token.return_value = h.ok(h.grant_response(make_jwt(), "rt"))
    w = OAuth2Wrapper(h.sdk, oauth2=h.oauth2)  # default validator

    assert (await w.login_with_password("a", "b")).is_ok()
    assert (await w.login_with_password("a", "other")).is_ok()
    assert jwks.call_count == 1  # cached for the process lifetime
    assert "Authorization" not in jwks.calls.last.request.headers


# ── login serialisation / idempotency ────────────────────────────────────────


async def test_identical_concurrent_logins_share_one_grant(h):
    gate = asyncio.Event()
    calls = 0

    async def slow_grant(**form):
        nonlocal calls
        calls += 1
        await gate.wait()
        return h.ok(h.grant_response("at", "rt"))

    h.oauth2.grant_token.side_effect = slow_grant
    w = wrapper_with(h, jwt_validator=None)

    first = asyncio.ensure_future(w.login_with_password("a", "b"))
    await asyncio.sleep(0)
    second = asyncio.ensure_future(w.login_with_password("a", "b"))
    await asyncio.sleep(0)
    gate.set()
    r1, r2 = await asyncio.gather(first, second)

    assert r1.is_ok() and r2.is_ok()
    assert calls == 1
    assert h.creds.calls.count("store_token") == 1
    assert r2.ok is r1.ok


async def test_different_concurrent_logins_run_one_after_another(h):
    active = 0
    peak = 0

    async def grant(**form):
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(0.01)
        active -= 1
        return h.ok(h.grant_response(f"at-{form['username']}", "rt"))

    h.oauth2.grant_token.side_effect = grant
    w = wrapper_with(h, jwt_validator=None)

    ra, rb = await asyncio.gather(w.login_with_password("alice", "x"), w.login_with_password("bob", "x"))

    assert peak == 1
    assert (ra.ok.access_token, rb.ok.access_token) == ("at-alice", "at-bob")
    assert h.creds.token.access_token == "at-bob"


async def test_sequential_identical_logins_second_uses_held_token(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    w = wrapper_with(h, jwt_validator=None)

    await w.login_with_password("a", "b")
    await w.login_with_password("a", "b")

    assert h.oauth2.grant_token.await_count == 1


async def test_login_finishing_after_logout_is_discarded(h):
    gate = asyncio.Event()

    async def slow_grant(**form):
        await gate.wait()
        return h.ok(h.grant_response("late", "late-rt"))

    h.oauth2.grant_token.side_effect = slow_grant
    h.oauth2.revoke_token.return_value = h.ok(None)
    w = wrapper_with(h, jwt_validator=None)

    pending = asyncio.ensure_future(w.login_with_password("a", "b"))
    await asyncio.sleep(0)
    await w.logout()
    gate.set()
    r = await pending

    assert r.is_err()
    assert h.creds.token is None
    assert h.oauth2.revoke_token.await_args.kwargs["token"] == "late-rt"


# ── server time ──────────────────────────────────────────────────────────────


async def test_successful_login_triggers_server_time_sync(h):
    synced = []
    h.sdk.sync_server_time_in_background = lambda: synced.append(1)
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    w = wrapper_with(h, jwt_validator=None)

    await w.login_with_password("a", "b")
    assert synced == [1]

    h.oauth2.grant_token.return_value = h.err("bad")
    await w.login_with_password("a", "other")
    assert synced == [1]  # failed login does not sync


async def test_successful_refresh_triggers_server_time_sync(h):
    synced = []
    h.sdk.sync_server_time_in_background = lambda: synced.append(1)
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")
    assert synced == [1]

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at-new", "rt-new"))
    refreshed = await h.creds.refresh_fn("rt")

    assert refreshed.access_token == "at-new"
    assert synced == [1, 1]  # refresh grant syncs like a login


async def test_failed_refresh_does_not_trigger_server_time_sync(h):
    synced = []
    h.sdk.sync_server_time_in_background = lambda: synced.append(1)
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    h.oauth2.grant_token.return_value = h.err("unavailable", status=503)
    with pytest.raises(Exception):
        await h.creds.refresh_fn("rt")

    assert synced == [1]


async def test_server_time_sync_failure_never_fails_refresh(h):
    def boom():
        raise RuntimeError("clock broke")

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")
    h.sdk.sync_server_time_in_background = boom

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at-new", "rt-new"))
    refreshed = await h.creds.refresh_fn("rt")

    assert refreshed.access_token == "at-new"


# ── login queue ──────────────────────────────────────────────────────────────


def ticket_response(position: int, poll: int = 1) -> Result:
    ticket = OauthmodelLoginQueueTicketResponse.from_dict({
        "ticket": "q-1",
        "position": position,
        "estimatedWaitingTimeInSeconds": position * 10,
        "playerPollingTimeInSeconds": poll,
        "reconnectExpiredAt": 0,
        "cancel": {"action": "DELETE", "href": "/x"},
        "refresh": {"action": "GET", "href": "/x"},
    })
    return Result.success(GrantTokenResult(accepted=ticket))


class FakeTicketInfo:
    def __init__(self, position: int) -> None:
        self.position = position
        self.estimated_waiting_time_in_seconds = position * 10
        self.player_polling_time_in_seconds = 1


class FakeQueueService:
    def __init__(self, positions: list[int]) -> None:
        self.positions = list(positions)
        self.refreshed: list[tuple[str, str]] = []
        self.cancelled: list[str] = []

    async def refresh_ticket(self, *, ticket_id: str, namespace: str | None = None):
        self.refreshed.append((ticket_id, namespace))
        return Result.success(FakeTicketInfo(self.positions.pop(0)))

    async def cancel_ticket(self, *, ticket_id: str, namespace: str | None = None):
        self.cancelled.append(ticket_id)
        return Result.success(None)


class FakeLoginQueue:
    def __init__(self, positions: list[int]) -> None:
        self.queue = FakeQueueService(positions)


class RawOauth2:
    """Oauth2Resource stand-in: the first grants answer ``results`` (e.g. a 202 ticket), later ones claim a token."""

    def __init__(self, h, results: list[Result]) -> None:
        self.results = list(results)
        self.first_forms: list[dict] = []
        self.grants: list[dict] = []
        self._h = h

    async def grant_token(self, **form):
        if self.results:
            self.first_forms.append(form)
            return self.results.pop(0)
        self.grants.append(form)
        return self._h.ok(self._h.grant_response("queued-at", "queued-rt"))


@pytest.fixture
def fast_sleep(monkeypatch):
    real = asyncio.sleep
    slept: list[float] = []

    async def sleep(delay, *a, **k):
        slept.append(delay)
        await real(0)

    monkeypatch.setattr(asyncio, "sleep", sleep)
    return slept


async def test_queue_is_polled_until_front_then_claimed(h, fast_sleep):
    queue = FakeLoginQueue([2, 0])
    oauth2 = RawOauth2(h, [ticket_response(5)])
    updates: list[QueueUpdate] = []
    w = OAuth2Wrapper(h.sdk, oauth2=oauth2, jwt_validator=None, login_queue=queue, on_queue_update=updates.append)

    r = await w.login_with_password("a", "b")

    assert r.is_ok(), r.err
    assert r.ok.access_token == "queued-at"
    assert [(u.position, u.estimated_wait_seconds, u.ticket_id) for u in updates] == [
        (5, 50, "q-1"), (2, 20, "q-1"), (0, 0, "q-1"),
    ]
    assert queue.queue.refreshed == [("q-1", "ns"), ("q-1", "ns")]
    assert 1 in fast_sleep  # honoured playerPollingTimeInSeconds
    assert oauth2.grants == [{
        "grant_type": "urn:ietf:params:oauth:grant-type:login_queue_ticket",
        "login_queue_ticket": "q-1",
    }]
    assert h.creds.token.access_token == "queued-at"


async def test_async_queue_callback_and_faulty_callback(h, fast_sleep):
    queue = FakeLoginQueue([0])
    oauth2 = RawOauth2(h, [ticket_response(1)])
    seen: list[int] = []

    async def cb(update):
        seen.append(update.position)
        raise RuntimeError("callback bug")

    w = OAuth2Wrapper(h.sdk, oauth2=oauth2, jwt_validator=None, login_queue=queue, on_queue_update=cb)
    r = await w.login_with_password("a", "b")

    assert r.is_ok()
    assert seen == [1, 0]


async def test_no_callback_polls_silently(h, fast_sleep):
    w = OAuth2Wrapper(h.sdk, oauth2=RawOauth2(h, [ticket_response(1)]), jwt_validator=None,
                      login_queue=FakeLoginQueue([0]))
    assert (await w.login_with_password("a", "b")).is_ok()


async def test_cancelling_a_queued_login_deletes_the_ticket(h, monkeypatch):
    queue = FakeLoginQueue([3])
    oauth2 = RawOauth2(h, [ticket_response(9)])
    waiting = asyncio.Event()
    real = asyncio.sleep

    async def sleep(delay, *a, **k):
        waiting.set()
        await real(30)

    monkeypatch.setattr(asyncio, "sleep", sleep)
    w = OAuth2Wrapper(h.sdk, oauth2=oauth2, jwt_validator=None, login_queue=queue)

    task = asyncio.ensure_future(w.login_with_password("a", "b"))
    await waiting.wait()
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task

    assert queue.queue.cancelled == ["q-1"]
    assert h.creds.token is None


async def test_queue_refresh_failure_cancels_ticket_and_fails(h, fast_sleep):
    queue = FakeLoginQueue([])

    async def failing_refresh(*, ticket_id, namespace=None):
        return h.err("ticket gone")

    queue.queue.refresh_ticket = failing_refresh
    w = OAuth2Wrapper(h.sdk, oauth2=RawOauth2(h, [ticket_response(4)]), jwt_validator=None, login_queue=queue)

    r = await w.login_with_password("a", "b")

    assert r.is_err()
    assert queue.queue.cancelled == ["q-1"]


async def test_200_union_is_a_normal_login(h):
    w = OAuth2Wrapper(h.sdk, oauth2=RawOauth2(h, [h.ok(h.grant_response("at", "rt"))]), jwt_validator=None)

    r = await w.login_with_password("a", "b")

    assert r.is_ok() and r.ok.access_token == "at"


async def test_queue_without_ticket_auth_support_fails_clearly(h):
    class OldQueue:
        class queue:  # generated today: no ticket_id parameter
            @staticmethod
            async def refresh_ticket(*, namespace=None):
                raise AssertionError("must not be called")

    w = OAuth2Wrapper(h.sdk, oauth2=RawOauth2(h, [ticket_response(2)]), jwt_validator=None, login_queue=OldQueue())

    r = await w.login_with_password("a", "b")

    assert r.is_err()
    assert "cannot poll" in r.err.message()
    assert h.creds.token is None
