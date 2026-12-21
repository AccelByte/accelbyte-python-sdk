# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Headless, MFA, link, simultaneous and token-exchange logins."""

from __future__ import annotations

import asyncio

import pytest

from accelbyte_sdk.services.iam.models import OauthmodelLoginQueueTicketResponse
from accelbyte_sdk.services.iam.oauth2 import (
    AuthenticateWithLinkResult,
    ExchangeTokenResult,
    GenerateTokenForHeadlessAccountResult,
    LoginSimultaneousResult,
    VerifyMfaCodeResult,
)
from accelbyte_sdk.wrappers.iam.oauth2 import OAuth2Wrapper, QueueUpdate

from .conftest import platform_model
from .test_oauth2_security import FakeLoginQueue, RawOauth2


def _cases(wrapper):
    return [
        ("generate_token_for_headless_account", GenerateTokenForHeadlessAccountResult,
         lambda: wrapper.generate_token_for_headless_account("lt"), {"linking_token": "lt"}),
        ("verify_mfa_code", VerifyMfaCodeResult,
         lambda: wrapper.verify_mfa_code("123456", "authenticator", "mt", True),
         {"code": "123456", "factor": "authenticator", "mfa_token": "mt", "remember_device": True}),
        ("authenticate_with_link", AuthenticateWithLinkResult,
         lambda: wrapper.authenticate_with_link("lt", "alice", "pw"),
         {"client_id": "cid", "linking_token": "lt", "password": "pw", "username": "alice"}),
        ("login_simultaneous", LoginSimultaneousResult,
         lambda: wrapper.login_simultaneous("steam", "t1", "psn", "t2"),
         {"native_platform": "steam", "native_platform_ticket": "t1",
          "simultaneous_platform": "psn", "simultaneous_ticket": "t2"}),
        ("exchange_token", ExchangeTokenResult, lambda: wrapper.exchange_token("code-1"), {"code": "code-1"}),
    ]


@pytest.mark.parametrize("index", range(5))
async def test_login_calls_generated_operation_stores_and_returns_token(h, index):
    name, result_type, invoke, expected = _cases(h.wrapper)[index]
    op = getattr(h.oauth2, name)
    op.return_value = h.ok(result_type(ok=platform_model("at", "rt")))

    r = await invoke()

    op.assert_awaited_once_with(**expected)
    assert r.ok.access_token == "at"
    assert h.creds.token.access_token == "at"
    assert h.creds.calls == ["set_refresh_fn", "store_token"]
    # Same identity: held token is returned without a second call.
    assert (await invoke()).ok.access_token == "at"
    op.assert_awaited_once()


async def test_login_simultaneous_optional_platform_defaults_to_none(h):
    h.oauth2.login_simultaneous.return_value = h.ok(LoginSimultaneousResult(ok=platform_model("at", "rt")))

    await h.wrapper.login_simultaneous("steam", "t1")

    h.oauth2.login_simultaneous.assert_awaited_once_with(
        native_platform="steam", native_platform_ticket="t1", simultaneous_platform=None, simultaneous_ticket=None
    )


async def test_login_error_is_returned_nothing_stored(h):
    h.oauth2.exchange_token.return_value = h.err("bad code")

    r = await h.wrapper.exchange_token("code-1")

    assert r.err.message() == "bad code"
    assert h.creds.calls == []


async def test_distinct_flows_with_same_value_do_not_share_identity(h):
    h.oauth2.exchange_token.return_value = h.ok(ExchangeTokenResult(ok=platform_model("at1", "rt")))
    h.oauth2.generate_token_for_headless_account.return_value = h.ok(
        GenerateTokenForHeadlessAccountResult(ok=platform_model("at2", "rt"))
    )

    await h.wrapper.exchange_token("x")
    r = await h.wrapper.generate_token_for_headless_account("x")

    assert r.ok.access_token == "at2"


async def test_login_queue_ticket_is_waited_out_then_claimed(h, monkeypatch):
    real = asyncio.sleep

    async def fast(delay, *a, **k):
        await real(0)

    monkeypatch.setattr(asyncio, "sleep", fast)
    ticket = OauthmodelLoginQueueTicketResponse.from_dict({
        "ticket": "q-1", "position": 3, "estimatedWaitingTimeInSeconds": 30,
        "playerPollingTimeInSeconds": 1, "reconnectExpiredAt": 0,
        "cancel": {"action": "DELETE", "href": "/x"}, "refresh": {"action": "GET", "href": "/x"},
    })
    oauth2 = RawOauth2(h, [h.ok(VerifyMfaCodeResult(accepted=ticket))])

    async def verify(**form):
        return await oauth2.grant_token(**form)

    oauth2.verify_mfa_code = verify
    updates: list[QueueUpdate] = []
    w = OAuth2Wrapper(
        h.sdk, oauth2=oauth2, jwt_validator=None, login_queue=FakeLoginQueue([0]), on_queue_update=updates.append
    )

    r = await w.verify_mfa_code("123456", "authenticator", "mt")

    assert r.is_ok(), r.err
    assert r.ok.access_token == "queued-at"
    assert [(u.position, u.ticket_id) for u in updates] == [(3, "q-1"), (0, "q-1")]
    assert h.creds.token.access_token == "queued-at"
