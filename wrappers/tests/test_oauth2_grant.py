# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.core.auth.errors import RefreshTokenRejected
from accelbyte_sdk.core.types.result import AccelByteError
from accelbyte_sdk.wrappers.iam import oauth2 as oauth2_module


def last_grant_kwargs(h, expected_calls: int) -> dict:
    assert h.oauth2.grant_token.await_count == expected_calls
    return h.oauth2.grant_token.await_args.kwargs


async def test_login_with_password_sends_password_grant_sets_refresh_fn_before_store(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))

    r = await h.wrapper.login_with_password("alice", "secret")

    assert last_grant_kwargs(h, 1) == {"grant_type": "password", "username": "alice", "password": "secret"}
    assert r.is_ok()
    assert r.ok.access_token == "at"
    assert h.creds.calls == ["set_refresh_fn", "store_token"]
    assert h.creds.token.access_token == "at"


async def test_login_client_sends_client_credentials_grant(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("cat", None))

    r = await h.wrapper.login_client()

    assert last_grant_kwargs(h, 1) == {"grant_type": "client_credentials"}
    assert r.ok.access_token == "cat"
    assert h.creds.calls == ["set_refresh_fn", "store_token"]


async def test_login_with_refresh_token_sends_refresh_token_grant(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at2", "rt2"))

    await h.wrapper.login_with_refresh_token("old-rt")

    assert last_grant_kwargs(h, 1) == {"grant_type": "refresh_token", "refresh_token": "old-rt"}


async def test_login_with_authorization_code_sends_authorization_code_grant(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))

    await h.wrapper.login_with_authorization_code("code-1", "verifier-1", "http://localhost/cb")

    assert last_grant_kwargs(h, 1) == {
        "grant_type": "authorization_code",
        "code": "code-1",
        "code_verifier": "verifier-1",
        "redirect_uri": "http://localhost/cb",
    }


async def test_login_with_authorization_code_defaults_optional_fields_to_none(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))

    await h.wrapper.login_with_authorization_code("code-1")

    kwargs = last_grant_kwargs(h, 1)
    assert kwargs["code_verifier"] is None
    assert kwargs["redirect_uri"] is None


async def test_grant_error_is_returned_nothing_stored(h):
    h.oauth2.grant_token.return_value = h.err("invalid credentials")

    r = await h.wrapper.login_with_password("alice", "wrong")

    assert r.is_err()
    assert r.err.message() == "invalid credentials"
    assert h.creds.calls == []


async def test_missing_access_token_login_queue_ticket_is_rejected_nothing_stored(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response(None, None))

    r = await h.wrapper.login_with_password("alice", "secret")

    assert r.is_err()
    assert r.err.message() == oauth2_module.NO_ACCESS_TOKEN_MESSAGE
    assert r.err.request().url == oauth2_module.GRANT_ENDPOINT
    assert h.creds.calls == []


async def test_blank_access_token_is_rejected(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("  ", "rt"))

    r = await h.wrapper.login_with_password("alice", "secret")

    assert r.err.message() == oauth2_module.NO_ACCESS_TOKEN_MESSAGE


async def test_null_response_body_is_rejected(h):
    h.oauth2.grant_token.return_value = h.ok(None)

    r = await h.wrapper.login_with_password("alice", "secret")

    assert r.err.message() == oauth2_module.NO_ACCESS_TOKEN_MESSAGE


async def test_generated_call_raises_becomes_err(h):
    h.oauth2.grant_token.side_effect = RuntimeError("boom")

    r = await h.wrapper.login_with_password("alice", "secret")

    assert r.is_err()
    assert r.err.message() == "boom"
    assert isinstance(r.err.cause(), RuntimeError)
    assert h.creds.calls == []


async def test_user_refresh_fn_sends_refresh_token_grant_returns_mapped_token(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at-new", "rt-new"))
    refreshed = await h.creds.refresh_fn("rt")

    assert last_grant_kwargs(h, 2) == {"grant_type": "refresh_token", "refresh_token": "rt"}
    assert refreshed.access_token == "at-new"
    assert refreshed.refresh_token == "rt-new"


async def test_user_refresh_fn_rejected_grant_raises_refresh_token_rejected(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    h.oauth2.grant_token.return_value = h.err("refresh token expired", status=400)

    with pytest.raises(RefreshTokenRejected, match="refresh token expired"):
        await h.creds.refresh_fn("rt")


async def test_user_refresh_fn_transient_error_raises_accelbyte_error(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", "rt"))
    await h.wrapper.login_with_password("alice", "secret")

    h.oauth2.grant_token.return_value = h.err("unavailable", status=503)

    with pytest.raises(AccelByteError, match="unavailable") as exc:
        await h.creds.refresh_fn("rt")
    assert not isinstance(exc.value, RefreshTokenRejected)


async def test_login_without_refresh_token_sets_no_refresh_fn(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at", None))

    r = await h.wrapper.login_with_password("alice", "secret")

    assert r.ok.access_token == "at"
    assert h.creds.refresh_fn is None
    assert h.creds.calls == ["set_refresh_fn(None)", "store_token"]


async def test_client_refresh_fn_regrants_client_credentials_ignoring_refresh_token(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("cat", None))
    await h.wrapper.login_client()

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("cat-new", None))
    refreshed = await h.creds.refresh_fn(None)

    assert last_grant_kwargs(h, 2) == {"grant_type": "client_credentials"}
    assert refreshed.access_token == "cat-new"


async def test_client_refresh_fn_error_raises_accelbyte_error_not_rejected(h):
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("cat", None))
    await h.wrapper.login_client()

    h.oauth2.grant_token.return_value = h.err("bad client", status=401)

    with pytest.raises(AccelByteError) as exc:
        await h.creds.refresh_fn(None)
    assert not isinstance(exc.value, RefreshTokenRejected)


async def test_login_with_stored_refresh_token_grants_with_persisted_token(h):
    h.creds.stored_refresh_token = "stored-rt"
    h.oauth2.grant_token.return_value = h.ok(h.grant_response("at3", "rt3"))

    r = await h.wrapper.login_with_stored_refresh_token()

    assert last_grant_kwargs(h, 1) == {"grant_type": "refresh_token", "refresh_token": "stored-rt"}
    assert r.ok.access_token == "at3"
    assert h.creds.calls == ["set_refresh_fn", "store_token"]


async def test_login_with_stored_refresh_token_fails_when_nothing_stored(h):
    r = await h.wrapper.login_with_stored_refresh_token()

    assert r.is_err()
    h.oauth2.grant_token.assert_not_awaited()
    assert h.creds.calls == []
