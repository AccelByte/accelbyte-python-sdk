# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
from unittest.mock import call

import pytest

from accelbyte_sdk.core.types.result import AccelByteError
from accelbyte_sdk.wrappers.iam import oauth2 as oauth2_module


def revoked_tokens(h) -> list[str]:
    return [c.kwargs["token"] for c in h.oauth2.revoke_token.await_args_list]


def stub_logout_ok(h) -> None:
    h.oauth2.logout.return_value = h.ok(None)
    h.oauth2.revoke_token.return_value = h.ok(None)


async def test_logout_detaches_refresh_logs_out_revokes_refresh_then_access_token_clears(h):
    await h.creds.store_token(h.token("at", "rt"))
    h.creds.calls.clear()
    stub_logout_ok(h)
    order = []
    h.oauth2.logout.side_effect = lambda: order.append("logout") or h.ok(None)
    h.oauth2.revoke_token.side_effect = lambda **kw: order.append(f"revoke:{kw['token']}") or h.ok(None)

    r = await h.wrapper.logout()

    assert r.is_ok()
    assert order == ["logout", "revoke:rt", "revoke:at"]
    assert h.creds.calls == ["set_refresh_fn(None)", "clear_token"]
    assert h.creds.token is None


async def test_logout_tracks_token_stored_by_refresh(h):
    await h.creds.store_token(h.token("at", "rt"))
    await h.creds.store_token(h.token("at2", "rt2"))  # e.g. stored by the credential manager after refresh
    stub_logout_ok(h)

    await h.wrapper.logout()

    assert revoked_tokens(h) == ["rt2", "at2"]


async def test_logout_failures_are_swallowed_token_still_cleared(h):
    await h.creds.store_token(h.token("at", "rt"))
    h.oauth2.logout.return_value = h.err("server down", status=503)
    h.oauth2.revoke_token.side_effect = OSError("io")

    r = await h.wrapper.logout()

    assert r.is_ok()
    assert h.creds.token is None
    assert h.creds.calls[-1] == "clear_token"


async def test_logout_generated_call_raises_token_still_cleared(h):
    await h.creds.store_token(h.token("at", "rt"))
    h.oauth2.logout.side_effect = RuntimeError("boom")
    h.oauth2.revoke_token.return_value = h.ok(None)

    r = await h.wrapper.logout()

    assert r.is_ok()
    assert h.creds.token is None
    assert revoked_tokens(h) == ["rt", "at"]


async def test_client_token_logout_only_revokes_access_token_and_clears_token(h):
    client_token = h.token("cat", None)
    client_token.user_id = None
    await h.creds.store_token(client_token)

    r = await h.wrapper.logout()

    assert r.is_ok()
    h.oauth2.logout.assert_not_awaited()
    assert revoked_tokens(h) == ["cat"]
    assert h.creds.token is None


async def test_logout_without_refresh_token_revokes_only_access_token(h):
    await h.creds.store_token(h.token("cat", None))
    h.oauth2.logout.return_value = h.ok(None)
    h.oauth2.revoke_token.return_value = h.ok(None)

    await h.wrapper.logout()

    h.oauth2.logout.assert_awaited_once()
    assert revoked_tokens(h) == ["cat"]
    assert h.creds.token is None


async def test_logout_without_token_skips_http_still_clears(h):
    r = await h.wrapper.logout()

    assert r.is_ok()
    h.oauth2.logout.assert_not_awaited()
    h.oauth2.revoke_token.assert_not_awaited()
    assert h.creds.calls == ["clear_token"]


# ── refresh-vs-logout race (session epoch) ──────────────────────────────────


async def test_refresh_fn_invoked_after_logout_fails_with_session_ended_no_grant_call(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")
    stub_logout_ok(h)

    # Capture the fn before logout, as a scheduled refresh would: set_refresh_fn(None)
    # in logout() must not be what stops it — the epoch check must.
    refresh_fn = h.creds.refresh_fn
    await h.wrapper.logout()

    with pytest.raises(AccelByteError, match=oauth2_module.SESSION_ENDED_MESSAGE):
        await refresh_fn("rt")
    # Exactly the login's own grant call — the refresh must not have issued a second one.
    assert h.oauth2.grant_token.await_count == 1


async def test_refresh_fn_grant_completes_after_logout_started_fails_and_revokes_new_refresh_token(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    release = asyncio.Event()

    async def slow_grant(**_):
        await release.wait()
        return h.ok(h.grant_response("at-new", "rt-new"))

    h.oauth2.grant_token.side_effect = slow_grant
    in_flight = asyncio.create_task(h.creds.refresh_fn("rt"))
    await asyncio.sleep(0)  # let the refresh reach the grant call

    stub_logout_ok(h)
    await h.wrapper.logout()
    release.set()

    with pytest.raises(AccelByteError, match=oauth2_module.SESSION_ENDED_MESSAGE):
        await in_flight
    assert "rt-new" in revoked_tokens(h)


async def test_refresh_fn_grant_fails_after_logout_reports_session_ended(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    release = asyncio.Event()

    async def slow_rejected_grant(**_):
        await release.wait()
        return h.err("refresh token revoked", status=400)

    h.oauth2.grant_token.side_effect = slow_rejected_grant
    in_flight = asyncio.create_task(h.creds.refresh_fn("rt"))
    await asyncio.sleep(0)

    stub_logout_ok(h)
    await h.wrapper.logout()
    release.set()

    # Not RefreshTokenRejected: that would make the credential manager drop whatever
    # session is current, which may already be a new login.
    with pytest.raises(AccelByteError, match=oauth2_module.SESSION_ENDED_MESSAGE):
        await in_flight


async def test_logout_revokes_late_stored_refresh_token_toctou_window(h):
    await h.creds.store_token(h.token("at", "rt"))
    h.oauth2.revoke_token.return_value = h.ok(None)

    # Simulate a refresh that passed the post-grant epoch check and stored a new token
    # (through the credential manager's normal store_token path) between logout()
    # reading the current token and the logout HTTP call returning.
    async def logout_with_late_store():
        await h.creds.store_token(h.token("at-late", "rt-late"))
        return h.ok(None)

    h.oauth2.logout.side_effect = logout_with_late_store

    await h.wrapper.logout()

    assert revoked_tokens(h) == ["rt", "rt-late", "at"]
    assert h.creds.token is None


async def test_login_client_refresh_fn_invoked_after_logout_fails_with_session_ended(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("cat", None))
    await h.wrapper.login_client()
    stub_logout_ok(h)

    refresh_fn = h.creds.refresh_fn
    await h.wrapper.logout()

    with pytest.raises(AccelByteError, match=oauth2_module.SESSION_ENDED_MESSAGE):
        await refresh_fn(None)
    assert h.oauth2.grant_token.await_count == 1


async def test_login_after_logout_installs_working_refresh_fn_fresh_epoch(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")
    stub_logout_ok(h)
    await h.wrapper.logout()

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at2", "rt2"))
    await h.wrapper.login_with_password("bob", "secret2")

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at3", "rt3"))
    refreshed = await h.creds.refresh_fn("rt2")

    assert refreshed.access_token == "at3"
    assert h.oauth2.grant_token.await_args == call(grant_type="refresh_token", refresh_token="rt2")
