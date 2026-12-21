# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import httpx
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache


async def test_full_sdk_raw_request(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/health").mock(return_value=httpx.Response(200, content=b'{"status":"ok"}'))
    sdk = AccelByteSDK(base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns", debugger=ConsoleDebugger(level=LogLevel.WARN), cache=InMemoryCache())
    result = await sdk.raw().get("https://demo.accelbyte.io/health").with_retry(ExponentialRetry(max_attempts=2, base_delay=0.001, cap=1.0, multiplier=2.0, jitter=0.0)).execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert b"ok" in result.ok.body


async def test_sdk_returns_raw_4xx_without_raising(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/forbidden").mock(return_value=httpx.Response(403, content=b"denied"))
    sdk = AccelByteSDK(base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns")
    result = await sdk.raw().get("https://demo.accelbyte.io/forbidden").execute()
    assert result.is_ok()
    assert result.ok.status_code == 403


async def test_two_sdk_instances_independent():
    sdk1 = AccelByteSDK(base_url="https://a.io", client_id="c1", client_secret="s1", namespace="n1")
    sdk2 = AccelByteSDK(base_url="https://b.io", client_id="c2", client_secret="s2", namespace="n2")
    assert sdk1.config.base_url() == "https://a.io"
    assert sdk2.config.base_url() == "https://b.io"
    assert sdk1 is not sdk2


async def test_service_registry_lazy_singleton():
    class MockService:
        def __init__(self, sdk): self.sdk = sdk

    sdk = AccelByteSDK(base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns")
    reg = sdk.service_registry()
    reg.register(MockService, lambda s: MockService(s))
    svc1 = await reg.get(MockService, sdk)
    svc2 = await reg.get(MockService, sdk)
    assert svc1 is svc2
    assert isinstance(svc1, MockService)
