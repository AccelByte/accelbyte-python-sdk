# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""End-to-end over the real generated Oauth2Resource and HTTP pipeline, with respx as transport.

These pin the wire contract: v4 grant endpoints, form fields, and that the token lands in
the SDK's real DefaultCredentialManager.
"""

import urllib.parse

import httpx
import pytest
import respx

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.clock import NoOpServerTimeClock
from accelbyte_sdk.wrappers import Wrappers
from accelbyte_sdk.wrappers.iam import oauth2 as oauth2_module

BASE = "https://demo.accelbyte.io"
GRANT_URL = f"{BASE}/iam/v4/oauth/token"
TOKEN_BODY = {
    "access_token": "at",
    "refresh_token": "rt",
    "expires_in": 3600,
    "refresh_expires_in": 86400,
    "token_type": "Bearer",
    "namespace": "ns",
    "user_id": "user-1",
}


class FixedDeviceId:
    def get_device_id(self) -> str:
        return "device-1"


@pytest.fixture
async def sdk():
    async with AccelByteSDK(
        base_url=BASE,
        client_id="cid",
        client_secret="csec",
        namespace="ns",
        device_id_provider=FixedDeviceId(),
        server_time=NoOpServerTimeClock(),
    ) as instance:
        yield instance


def form_of(route) -> dict[str, list[str]]:
    return urllib.parse.parse_qs(route.calls.last.request.content.decode())


@respx.mock
async def test_password_grant_form(sdk):
    route = respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))

    r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_password("alice", "secret")

    assert r.is_ok(), str(r.err)
    assert form_of(route) == {"grant_type": ["password"], "username": ["alice"], "password": ["secret"]}
    assert route.calls.last.request.headers["Authorization"].startswith("Basic ")
    assert (await sdk.credentials.get_valid_token()).ok == "at"


@respx.mock
async def test_client_credentials_grant_form(sdk):
    route = respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json={**TOKEN_BODY, "refresh_token": None}))

    r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_client()

    assert r.is_ok(), str(r.err)
    assert form_of(route) == {"grant_type": ["client_credentials"]}


@respx.mock
async def test_refresh_token_grant_form(sdk):
    route = respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))

    await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_refresh_token("old-rt")

    assert form_of(route) == {"grant_type": ["refresh_token"], "refresh_token": ["old-rt"]}


@respx.mock
async def test_authorization_code_grant_form(sdk):
    route = respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))

    await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_authorization_code("code-1", "verifier-1", "http://localhost/cb")

    assert form_of(route) == {
        "grant_type": ["authorization_code"],
        "code": ["code-1"],
        "code_verifier": ["verifier-1"],
        "redirect_uri": ["http://localhost/cb"],
    }


@respx.mock
async def test_authorization_code_grant_omits_unset_optional_fields(sdk):
    route = respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))

    await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_authorization_code("code-1")

    assert form_of(route) == {"grant_type": ["authorization_code"], "code": ["code-1"]}


@respx.mock
async def test_platform_grant_form(sdk):
    route = respx.post(f"{BASE}/iam/v4/oauth/platforms/steam/token").mock(
        return_value=httpx.Response(200, json=TOKEN_BODY)
    )

    r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_platform("steam", "steam-ticket")

    assert r.is_ok(), str(r.err)
    assert form_of(route) == {"platform_token": ["steam-ticket"]}


@respx.mock
async def test_device_grant_form(sdk):
    route = respx.post(f"{BASE}/iam/v4/oauth/platforms/device/token").mock(
        return_value=httpx.Response(200, json=TOKEN_BODY)
    )

    r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_device_id()

    assert r.is_ok(), str(r.err)
    # The server accepts exactly one of device_id and platform_token for the device platform.
    assert form_of(route) == {"device_id": ["device-1"]}


@respx.mock
async def test_login_queue_ticket_response_is_err_and_nothing_stored(sdk, monkeypatch):
    ticket = {
        "ticket": "q-1", "position": 10, "estimatedWaitingTimeInSeconds": 100,
        "playerPollingTimeInSeconds": 1, "reconnectExpiredAt": 0,
        "cancel": {"action": "DELETE", "href": "/x"}, "refresh": {"action": "GET", "href": "/x"},
    }
    respx.post(GRANT_URL).mock(return_value=httpx.Response(202, json=ticket))
    respx.get(f"{BASE}/login-queue/v1/namespaces/ns/ticket").mock(return_value=httpx.Response(401, json={}))
    respx.delete(f"{BASE}/login-queue/v1/namespaces/ns/ticket").mock(return_value=httpx.Response(204))

    async def no_sleep(*_a, **_k):
        return None

    monkeypatch.setattr(oauth2_module.asyncio, "sleep", no_sleep)

    r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_password("alice", "secret")

    assert r.is_err()  # the queue ticket was rejected while polling; no token was granted
    assert (await sdk.credentials.get_valid_token()).is_err()


@respx.mock
async def test_logout_calls_logout_then_revoke_refresh_then_access_and_clears(sdk):
    respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))
    logout = respx.post(f"{BASE}/iam/v3/logout").mock(return_value=httpx.Response(204))
    revoke = respx.post(f"{BASE}/iam/v3/oauth/revoke").mock(return_value=httpx.Response(200))
    oauth2 = Wrappers(sdk, jwt_validator=None).iam.oauth2
    await oauth2.login_with_password("alice", "secret")

    r = await oauth2.logout()

    assert r.is_ok()
    assert logout.calls.last.request.headers["Authorization"] == "Bearer at"
    assert [urllib.parse.parse_qs(c.request.content.decode()) for c in revoke.calls] == [
        {"token": ["rt"]},
        {"token": ["at"]},
    ]
    assert respx.calls[-3].request.url.path == "/iam/v3/logout"
    assert respx.calls[-2].request.url.path == "/iam/v3/oauth/revoke"
    assert respx.calls[-1].request.url.path == "/iam/v3/oauth/revoke"
    assert (await sdk.credentials.get_valid_token()).is_err()


@respx.mock
async def test_logout_server_errors_still_ok_and_cleared(sdk):
    respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))
    respx.post(f"{BASE}/iam/v3/logout").mock(return_value=httpx.Response(500))
    respx.post(f"{BASE}/iam/v3/oauth/revoke").mock(side_effect=httpx.ConnectError("down"))
    oauth2 = Wrappers(sdk, jwt_validator=None).iam.oauth2
    await oauth2.login_with_password("alice", "secret")

    r = await oauth2.logout()

    assert r.is_ok()
    assert (await sdk.credentials.get_valid_token()).is_err()


@respx.mock
async def test_login_validates_jwt_against_real_jwks_endpoint(sdk):
    from .jwt_support import jwk, make_jwt

    jwks = respx.get(f"{BASE}/iam/v3/oauth/jwks").mock(
        return_value=httpx.Response(200, json={"keys": [jwk("kid-1")]})
    )
    jwt = make_jwt()
    respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json={**TOKEN_BODY, "access_token": jwt}))

    r = await Wrappers(sdk).iam.oauth2.login_with_password("alice", "secret")

    assert r.is_ok(), str(r.err)
    assert jwks.call_count == 1
    assert (await sdk.credentials.get_valid_token()).ok == jwt


@respx.mock
async def test_login_with_forged_jwt_is_rejected(sdk):
    from .jwt_support import jwk, make_jwt

    respx.get(f"{BASE}/iam/v3/oauth/jwks").mock(return_value=httpx.Response(200, json={"keys": [jwk("kid-1")]}))
    respx.post(GRANT_URL).mock(
        return_value=httpx.Response(200, json={**TOKEN_BODY, "access_token": make_jwt(sign_with="kid-2")})
    )

    r = await Wrappers(sdk).iam.oauth2.login_with_password("alice", "secret")

    assert r.is_err()
    assert r.err.ags_code() == "SignatureMismatch"
    assert (await sdk.credentials.get_valid_token()).is_err()


@respx.mock
async def test_login_triggers_public_server_time_sync():
    import asyncio

    time_route = respx.get(f"{BASE}/basic/v1/public/misc/time").mock(
        return_value=httpx.Response(200, json={"currentTime": "2026-01-01T00:00:00Z"})
    )
    respx.post(GRANT_URL).mock(return_value=httpx.Response(200, json=TOKEN_BODY))
    async with AccelByteSDK(
        base_url=BASE, client_id="cid", client_secret="csec", namespace="ns",
        device_id_provider=FixedDeviceId(),
    ) as sdk:
        r = await Wrappers(sdk, jwt_validator=None).iam.oauth2.login_with_password("alice", "secret")
        for _ in range(50):
            if sdk.server_time.is_synced():
                break
            await asyncio.sleep(0.01)

        assert r.is_ok()
        assert time_route.call_count == 1
        assert "Authorization" not in time_route.calls.last.request.headers
        assert sdk.server_time.is_synced()
