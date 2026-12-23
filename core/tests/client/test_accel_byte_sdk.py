# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import httpx
import pytest
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.auth.default_credential_manager import DefaultCredentialManager
from accelbyte_sdk.core.interfaces import CredentialManager
from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.result import AccelByteError
from accelbyte_sdk.core.types.token_data import TokenData, StoredTokenData


def make_sdk(**kwargs) -> AccelByteSDK:
    defaults = dict(base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns")
    return AccelByteSDK(**{**defaults, **kwargs})


def test_sdk_constructs():
    assert make_sdk() is not None


def test_sdk_exposes_config():
    sdk = make_sdk()
    assert sdk.config.base_url() == "https://demo.accelbyte.io"


def test_sdk_exposes_credentials():
    assert isinstance(make_sdk().credentials, DefaultCredentialManager)


def test_sdk_exposes_debugger():
    assert isinstance(make_sdk().debugger, ConsoleDebugger)


def test_sdk_exposes_default_device_id_provider():
    from accelbyte_sdk.core.auth.default_device_id_provider import DefaultDeviceIdProvider
    assert isinstance(make_sdk().device_id_provider, DefaultDeviceIdProvider)


def test_sdk_uses_injected_device_id_provider():
    class FixedDeviceId:
        def get_device_id(self) -> str:
            return "device-1"

    provider = FixedDeviceId()
    assert make_sdk(device_id_provider=provider).device_id_provider is provider


def test_sdk_default_token_storage_is_in_memory():
    from accelbyte_sdk.core.auth.in_memory_token_storage import InMemoryTokenStorage
    assert isinstance(make_sdk().credentials._storage, InMemoryTokenStorage)


def test_sdk_passes_publisher_namespace_to_default_device_id_provider(tmp_path, monkeypatch):
    import uuid
    from accelbyte_sdk.core.auth.default_device_id_provider import DefaultDeviceIdProvider, _hmac_sha1_hex
    monkeypatch.setattr(uuid, "getnode", lambda: 0xA2B2C3D4E5F6)
    sdk = make_sdk(publisher_namespace="pubns")
    provider = sdk.device_id_provider
    assert isinstance(provider, DefaultDeviceIdProvider)
    assert provider._hmac_key == "pubns"
    # Without a persisted id the default provider derives the MAC level with the publisher namespace key.
    provider._persist_path = tmp_path / "device_id"
    assert provider.get_device_id() == _hmac_sha1_hex("a2b2c3d4e5f6", "pubns")


def test_sdk_raw_returns_builder():
    assert isinstance(make_sdk().raw(), HttpRequestBuilder)


def test_sdk_missing_required_raises():
    with pytest.raises(AccelByteError) as exc:
        AccelByteSDK(client_id="x", client_secret="y", namespace="z")
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_multiple_instances_are_independent():
    sdk1 = make_sdk(namespace="ns1")
    sdk2 = make_sdk(namespace="ns2")
    assert sdk1.config.namespace() == "ns1"
    assert sdk2.config.namespace() == "ns2"


async def test_sdk_raw_execute_works(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/ping").mock(return_value=httpx.Response(200, content=b"pong"))
    result = await make_sdk().raw().get("https://demo.accelbyte.io/ping").execute()
    assert result.is_ok()
    assert result.ok.status_code == 200


async def test_sdk_close_closes_owned_http_client():
    sdk = make_sdk()
    pool = await sdk._http_client._inner._get_client()
    await sdk.close()
    assert pool.is_closed


async def test_sdk_close_does_not_close_external_http_client():
    external = DefaultHttpClient()
    pool = await external._get_client()
    sdk = make_sdk(http_client=external)
    await sdk.close()
    assert not pool.is_closed
    await external.aclose()


async def test_sdk_async_context_manager_closes():
    async with make_sdk() as sdk:
        pool = await sdk._http_client._inner._get_client()
    assert pool.is_closed


async def test_sdk_close_does_not_dispose_external_scheduler():
    from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler
    ext_scheduler = DefaultScheduler()
    sdk = make_sdk(scheduler=ext_scheduler)
    assert not sdk._owns_scheduler
    await sdk.close()
    # scheduler still usable â€” sdk did not dispose it
    assert ext_scheduler._tasks == []
    await ext_scheduler.dispose()


async def test_create_calls_restore_on_credential_manager():
    restore_called = False

    class TrackingCredentialManager(CredentialManager):
        async def get_valid_token(self): ...
        async def store_token(self, token): ...
        async def clear_token(self): ...
        async def on_bearer_rejected(self, rejected_token=None): ...
        def set_refresh_fn(self, fn): ...
        def add_token_listener(self, listener_id, fn): ...
        def remove_token_listener(self, listener_id): ...
        async def restore(self):
            nonlocal restore_called
            restore_called = True

    mgr = TrackingCredentialManager()
    sdk = await AccelByteSDK.create(
        base_url="https://demo.accelbyte.io",
        client_id="cid",
        client_secret="csec",
        namespace="ns",
        credential_manager=mgr,
    )
    assert restore_called
    await sdk.close()


async def test_create_succeeds_with_empty_storage():
    sdk = await AccelByteSDK.create(
        base_url="https://demo.accelbyte.io",
        client_id="cid",
        client_secret="csec",
        namespace="ns",
    )
    assert isinstance(sdk, AccelByteSDK)
    result = await sdk.credentials.get_valid_token()
    assert result.is_err()
    await sdk.close()


async def test_sdk_returns_raw_4xx(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/forbidden").mock(return_value=httpx.Response(403, content=b"denied"))
    result = await make_sdk().raw().get("https://demo.accelbyte.io/forbidden").execute()
    assert result.is_ok()
    assert result.ok.status_code == 403
