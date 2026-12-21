# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import httpx

URL = "https://demo.accelbyte.io/ping"


async def _namespace_sent(h, respx_mock) -> list[str]:
    seen: list[list[str]] = []

    def handler(request):
        seen.append(request.headers.get_list("namespace"))
        return httpx.Response(200)

    respx_mock.get(URL).mock(side_effect=handler)
    assert (await h.sdk.raw().get(URL).execute()).is_ok()
    return seen[-1]


async def test_namespace_header_is_configured_namespace_before_login(h, respx_mock):
    assert await _namespace_sent(h, respx_mock) == ["ns"]


async def test_token_namespace_replaces_header_and_logout_reverts(h, respx_mock):
    tok = h.token("at", "rt")
    tok.namespace = "other-ns"
    await h.creds.store_token(tok)
    assert await _namespace_sent(h, respx_mock) == ["other-ns"]

    # A refreshed token stored later is tracked too.
    refreshed = h.token("at2", "rt2")
    refreshed.namespace = "third-ns"
    await h.creds.store_token(refreshed)
    assert await _namespace_sent(h, respx_mock) == ["third-ns"]

    h.oauth2.logout.return_value = h.ok(None)
    h.oauth2.revoke_token.return_value = h.ok(None)
    await h.wrapper.logout()
    assert await _namespace_sent(h, respx_mock) == ["ns"]


async def test_token_without_namespace_keeps_current_value(h, respx_mock):
    await h.creds.store_token(h.token("at", "rt"))
    assert await _namespace_sent(h, respx_mock) == ["ns"]
