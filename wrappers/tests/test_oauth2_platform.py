# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.wrappers.iam import oauth2 as oauth2_module


async def test_login_with_platform_sends_platform_grant_stores_token(h):
    h.oauth2.grant_by_platform.return_value = h.ok(h.platform_response("pat", "prt"))

    r = await h.wrapper.login_with_platform("steam", "steam-ticket")

    h.oauth2.grant_by_platform.assert_awaited_once_with(platform_id="steam", platform_token="steam-ticket")
    assert r.ok.access_token == "pat"
    assert h.creds.calls == ["set_refresh_fn", "store_token"]


async def test_login_with_device_id_uses_provider_device_id(h):
    h.oauth2.grant_by_platform.return_value = h.ok(h.platform_response("dat", "drt"))

    r = await h.wrapper.login_with_device_id()

    h.oauth2.grant_by_platform.assert_awaited_once_with(
        platform_id=oauth2_module.DEVICE_PLATFORM_ID,
        device_id="device-1",
    )
    assert r.ok.access_token == "dat"


@pytest.mark.parametrize("device_id", ["  ", "", None])
async def test_login_with_device_id_blank_device_id_returns_err_without_call(make_harness, device_id):
    h = make_harness(device_id=device_id)

    r = await h.wrapper.login_with_device_id()

    assert r.is_err()
    assert r.err.message() == oauth2_module.DEVICE_ID_UNAVAILABLE_MESSAGE
    assert r.err.request().url == oauth2_module.PLATFORM_ENDPOINT
    h.oauth2.grant_by_platform.assert_not_awaited()
    assert h.creds.calls == []


async def test_login_with_device_id_no_provider_returns_err(make_harness):
    h = make_harness()
    h.sdk.device_id_provider = None

    r = await h.wrapper.login_with_device_id()

    assert r.err.message() == oauth2_module.DEVICE_ID_UNAVAILABLE_MESSAGE
    h.oauth2.grant_by_platform.assert_not_awaited()


async def test_login_with_device_id_provider_raises_returns_err(make_harness):
    h = make_harness()

    class Broken:
        def get_device_id(self) -> str:
            raise OSError("disk")

    h.sdk.device_id_provider = Broken()

    r = await h.wrapper.login_with_device_id()

    assert r.err.message() == oauth2_module.DEVICE_ID_UNAVAILABLE_MESSAGE
    h.oauth2.grant_by_platform.assert_not_awaited()


async def test_platform_login_missing_access_token_is_rejected(h):
    h.oauth2.grant_by_platform.return_value = h.ok(h.platform_response(None, None))

    r = await h.wrapper.login_with_platform("steam", "t")

    assert r.err.message() == oauth2_module.NO_ACCESS_TOKEN_MESSAGE
    assert r.err.request().url == oauth2_module.PLATFORM_ENDPOINT
    assert h.creds.calls == []


async def test_platform_login_refresh_fn_uses_v4_refresh_token_grant(h):
    h.oauth2.grant_by_platform.return_value = h.ok(h.platform_response("pat", "prt"))
    await h.wrapper.login_with_platform("steam", "steam-ticket")

    h.oauth2.grant_token.return_value = h.ok(h.grant_response("pat-new", "prt-new"))
    refreshed = await h.creds.refresh_fn("prt")

    h.oauth2.grant_token.assert_awaited_once_with(grant_type="refresh_token", refresh_token="prt")
    assert refreshed.access_token == "pat-new"
