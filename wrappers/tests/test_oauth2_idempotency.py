# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Login idempotency contract: held-token shortcut, same-key joining, force, serialisation."""

import asyncio
from datetime import datetime, timedelta, timezone

from accelbyte_sdk.wrappers.iam import oauth2 as oauth2_module


def counting_grant(h):
    """Grant that mints a distinct token per call and records the usernames it was asked for."""
    seen: list[str] = []

    async def grant(**form):
        seen.append(form.get("username", form["grant_type"]))
        return h.ok(h.grant_response(f"at-{len(seen)}", f"rt-{len(seen)}"))

    h.oauth2.grant_token.side_effect = grant
    return seen


async def test_same_identity_while_valid_returns_held_token_no_grant(h):
    counting_grant(h)
    first = await h.wrapper.login_with_password("a", "b")
    second = await h.wrapper.login_with_password("a", "b")

    assert h.oauth2.grant_token.await_count == 1
    assert second.is_ok() and second.ok.access_token == first.ok.access_token


async def test_force_grants_again(h):
    counting_grant(h)
    await h.wrapper.login_with_password("a", "b")
    forced = await h.wrapper.login_with_password("a", "b", force=True)

    assert h.oauth2.grant_token.await_count == 2
    assert forced.ok.access_token == "at-2"


async def test_different_identity_grants_and_replaces_snapshot(h):
    counting_grant(h)
    await h.wrapper.login_with_password("a", "b")
    other = await h.wrapper.login_with_password("c", "d")
    assert h.oauth2.grant_token.await_count == 2
    assert other.ok.access_token == "at-2"

    again = await h.wrapper.login_with_password("a", "b")  # first identity no longer held
    assert h.oauth2.grant_token.await_count == 3
    assert again.ok.access_token == "at-3"


async def test_concurrent_same_key_logins_share_one_grant(h):
    gate = asyncio.Event()
    grants = 0

    async def grant(**form):
        nonlocal grants
        grants += 1
        await gate.wait()
        return h.ok(h.grant_response("at", "rt"))

    h.oauth2.grant_token.side_effect = grant
    tasks = [asyncio.ensure_future(h.wrapper.login_with_password("a", "b")) for _ in range(10)]
    await asyncio.sleep(0)
    await asyncio.sleep(0)
    gate.set()
    results = await asyncio.gather(*tasks)

    assert grants == 1
    assert all(r.is_ok() for r in results)
    assert {r.ok.access_token for r in results} == {"at"}
    assert len({id(r.ok) for r in results}) == 1


async def test_concurrent_different_keys_serialise_and_last_wins(h):
    events: list[str] = []

    async def grant(**form):
        user = form["username"]
        events.append(f"start:{user}")
        await asyncio.sleep(0.01)
        events.append(f"end:{user}")
        return h.ok(h.grant_response(f"at-{user}", "rt"))

    h.oauth2.grant_token.side_effect = grant
    ra, rb = await asyncio.gather(
        h.wrapper.login_with_password("alice", "x"), h.wrapper.login_with_password("bob", "x")
    )

    assert h.oauth2.grant_token.await_count == 2
    assert events == ["start:alice", "end:alice", "start:bob", "end:bob"]
    assert (ra.ok.access_token, rb.ok.access_token) == ("at-alice", "at-bob")
    # snapshot is bob's: bob is served from the held token, alice grants again
    await h.wrapper.login_with_password("bob", "x")
    assert h.oauth2.grant_token.await_count == 2
    await h.wrapper.login_with_password("alice", "x")
    assert h.oauth2.grant_token.await_count == 3


async def test_token_near_expiry_grants_again(h):
    counting_grant(h)
    await h.wrapper.login_with_password("a", "b")
    h.creds.token.issued_at = datetime.now(timezone.utc) - timedelta(
        seconds=h.creds.token.expires_in - oauth2_module.EXPIRY_SKEW_SECONDS + 1
    )

    renewed = await h.wrapper.login_with_password("a", "b")

    assert h.oauth2.grant_token.await_count == 2
    assert renewed.ok.access_token == "at-2"


async def test_failed_login_releases_slot(h):
    h.oauth2.grant_token.return_value = h.err("nope", status=400)
    failed = await h.wrapper.login_with_password("a", "b")
    assert failed.is_err()

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    ok = await h.wrapper.login_with_password("a", "b")

    assert ok.is_ok()
    assert h.oauth2.grant_token.await_count == 2


async def test_joiners_share_error_unchanged(h):
    gate = asyncio.Event()

    async def grant(**form):
        await gate.wait()
        return h.err("denied", status=400)

    h.oauth2.grant_token.side_effect = grant
    t1 = asyncio.ensure_future(h.wrapper.login_with_password("a", "b"))
    await asyncio.sleep(0)
    t2 = asyncio.ensure_future(h.wrapper.login_with_password("a", "b"))
    await asyncio.sleep(0)
    gate.set()
    r1, r2 = await asyncio.gather(t1, t2)

    assert h.oauth2.grant_token.await_count == 1
    assert r1.is_err() and r2 is r1


async def test_joiner_cancellation_abandons_only_its_wait(h):
    gate = asyncio.Event()

    async def grant(**form):
        await gate.wait()
        return h.ok(h.grant_response("at", "rt"))

    h.oauth2.grant_token.side_effect = grant
    owner = asyncio.ensure_future(h.wrapper.login_with_password("a", "b"))
    await asyncio.sleep(0)
    joiner = asyncio.ensure_future(h.wrapper.login_with_password("a", "b"))
    await asyncio.sleep(0)
    joiner.cancel()
    gate.set()

    assert (await owner).is_ok()
    assert joiner.cancelled()


async def test_logout_during_inflight_login_reports_session_ended_no_token(h):
    gate = asyncio.Event()

    async def grant(**form):
        await gate.wait()
        return h.ok(h.grant_response("late", "late-rt"))

    h.oauth2.grant_token.side_effect = grant
    h.oauth2.revoke_token.return_value = h.ok(None)
    pending = asyncio.ensure_future(h.wrapper.login_with_password("a", "b"))
    await asyncio.sleep(0)
    await h.wrapper.logout()
    gate.set()
    r = await pending

    assert r.is_err()
    assert oauth2_module.SESSION_ENDED_MESSAGE in r.err.message()
    assert h.creds.token is None


async def test_login_after_logout_grants_again(h):
    counting_grant(h)
    h.oauth2.logout.return_value = h.ok(None)
    h.oauth2.revoke_token.return_value = h.ok(None)
    await h.wrapper.login_with_password("a", "b")
    await h.wrapper.logout()

    again = await h.wrapper.login_with_password("a", "b")

    assert h.oauth2.grant_token.await_count == 2
    assert again.ok.access_token == "at-2"
