# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Typed options (token_refresh, retry, logging, cache) reach their consumers."""
import httpx
import pytest
from datetime import datetime, timezone
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache
from accelbyte_sdk.core.cache.noop_cache import NoOpCache
from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.types import LogLevel
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.sdk_options import RetryOptions
from accelbyte_sdk.core.types.token_data import TokenData

REQ = dict(base_url="https://demo.accelbyte.io", client_id="c", client_secret="s")


def test_log_level_option_configures_debugger():
    sdk = AccelByteSDK(**REQ, log_level="Debug")
    assert isinstance(sdk.debugger, ConsoleDebugger)
    assert sdk.debugger.level() is LogLevel.DEBUG


def test_default_debugger_level_is_warn():
    assert AccelByteSDK(**REQ).debugger.level() is LogLevel.WARN


def test_credential_manager_uses_token_refresh_options():
    sdk = AccelByteSDK(
        **REQ,
        token_refresh_threshold=0.5, token_refresh_max_retries=2,
        token_refresh_base_delay_ms=5000, token_refresh_max_delay_ms=20000,
    )
    mgr = sdk.credentials
    assert mgr._REFRESH_THRESHOLD == 0.5
    assert mgr._BACKOFF_MAX_RETRIES == 2
    assert mgr._BACKOFF_BASE == 5.0
    assert mgr._BACKOFF_CAP == 20.0


async def test_token_refresh_threshold_decides_validity():
    sdk = AccelByteSDK(**REQ, token_refresh_threshold=0.1)
    try:
        await sdk.credentials.store_token(TokenData(
            access_token="t", expires_in=1000, issued_at=datetime.fromtimestamp(
                datetime.now(timezone.utc).timestamp() - 200, timezone.utc),
        ))
        # 200s elapsed of 1000s: valid at the default 0.8 threshold, stale at 0.1.
        assert (await sdk.credentials.get_valid_token()).is_err()
    finally:
        await sdk.close()


def test_cache_option_enables_in_memory_cache():
    assert isinstance(AccelByteSDK(**REQ, http_enable_cache=True)._cache, InMemoryCache)
    assert isinstance(AccelByteSDK(**REQ)._cache, NoOpCache)


def test_exponential_retry_from_options():
    policy = ExponentialRetry.from_options(RetryOptions(max=2, base_delay=0.5, max_delay=4.0, jitter=0.0))
    req = HttpRequest(method="GET", url="https://x")
    resp = HttpResponse(status_code=503)
    assert policy.should_retry(req, 1, resp, None) == (True, 0.5)
    assert policy.should_retry(req, 2, resp, None) == (True, 1.0)
    assert policy.should_retry(req, 3, resp, None) == (False, 0.0)


async def test_with_retry_default_uses_configured_settings(respx_mock):
    route = respx_mock.get("https://demo.accelbyte.io/x").mock(side_effect=[
        httpx.Response(503), httpx.Response(200, content=b"ok"),
    ])
    sdk = AccelByteSDK(
        **REQ, http_retry_max=3, http_retry_base_delay_ms=1, http_retry_jitter_factor=0,
        debugger=NoOpDebugger(),
    )
    try:
        result = await sdk.raw().get("https://demo.accelbyte.io/x").with_retry().execute()
    finally:
        await sdk.close()
    assert result.ok.status_code == 200
    assert route.call_count == 2


async def test_body_logging_opt_in(capsys, respx_mock):
    respx_mock.post("https://demo.accelbyte.io/b").mock(return_value=httpx.Response(
        200, content=b'{"ok":1}', headers={"Content-Type": "application/json"}))
    sdk = AccelByteSDK(**REQ, log_level="Verbose", http_enable_body_logging=True)
    try:
        await sdk.raw().post("https://demo.accelbyte.io/b").with_json_body({"password": "hunter2", "a": 1}).execute()
    finally:
        await sdk.close()
    out = capsys.readouterr().out
    assert '"a": 1' in out and '{"ok": 1}' in out  # bodies are re-rendered after redaction
    assert "hunter2" not in out


async def test_no_trace_strings_built_when_level_above_trace(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/q").mock(return_value=httpx.Response(200))
    calls = []

    class Spy(NoOpDebugger):
        def level(self):
            return LogLevel.WARN

        def trace(self, msg, *fields):
            calls.append(msg)

    sdk = AccelByteSDK(**REQ, debugger=Spy())
    try:
        await sdk.raw().get("https://demo.accelbyte.io/q").execute()
    finally:
        await sdk.close()
    assert calls == []


def test_scheduler_always_exposed():
    sdk = AccelByteSDK(**REQ)
    assert sdk.scheduler is not None


async def test_http_enable_cache_caches_get_by_default(respx_mock):
    route = respx_mock.get("https://demo.accelbyte.io/x").mock(return_value=httpx.Response(200, content=b"a"))
    sdk = AccelByteSDK(**REQ, http_enable_cache=True, debugger=NoOpDebugger())
    for _ in range(2):
        result = await sdk.raw().get("https://demo.accelbyte.io/x").execute()
        assert result.ok.body == b"a"
    assert route.call_count == 1
    await sdk.close()


async def test_cache_disabled_by_default(respx_mock):
    route = respx_mock.get("https://demo.accelbyte.io/x").mock(return_value=httpx.Response(200, content=b"a"))
    sdk = AccelByteSDK(**REQ, debugger=NoOpDebugger())
    for _ in range(2):
        await sdk.raw().get("https://demo.accelbyte.io/x").execute()
    assert route.call_count == 2
    await sdk.close()


async def test_auto_cache_honours_no_store_and_clears_on_write(respx_mock):
    nostore = respx_mock.get("https://demo.accelbyte.io/ns").mock(
        return_value=httpx.Response(200, headers={"Cache-Control": "no-store"}, content=b"a"))
    cached = respx_mock.get("https://demo.accelbyte.io/c").mock(return_value=httpx.Response(200, content=b"a"))
    respx_mock.post("https://demo.accelbyte.io/c").mock(return_value=httpx.Response(200))
    sdk = AccelByteSDK(**REQ, http_enable_cache=True, debugger=NoOpDebugger())
    for _ in range(2):
        await sdk.raw().get("https://demo.accelbyte.io/ns").execute()
    assert nostore.call_count == 2
    await sdk.raw().get("https://demo.accelbyte.io/c").execute()
    await sdk.raw().get("https://demo.accelbyte.io/c").execute()
    assert cached.call_count == 1
    await sdk.raw().post("https://demo.accelbyte.io/c").execute()
    await sdk.raw().get("https://demo.accelbyte.io/c").execute()
    assert cached.call_count == 2
    await sdk.close()


async def test_request_timeout_defaults_to_config_and_can_be_overridden(respx_mock):
    seen = []

    class Recorder:
        async def send(self, request):
            seen.append(request.timeout)
            from accelbyte_sdk.core.types.result import Result
            return Result.success(HttpResponse(status_code=200))

        async def aclose(self):
            pass

    sdk = AccelByteSDK(**REQ, http_timeout_secs=7, http_client=Recorder(), debugger=NoOpDebugger())
    await sdk.raw().get("https://demo.accelbyte.io/x").execute()
    await sdk.raw().get("https://demo.accelbyte.io/x").with_timeout(2).execute()
    assert seen == [7, 2]
    await sdk.close()


async def test_default_http_client_applies_per_request_timeout(respx_mock):
    respx_mock.get("https://demo.accelbyte.io/slow").mock(side_effect=httpx.ReadTimeout("slow"))
    sdk = AccelByteSDK(**REQ, debugger=NoOpDebugger())
    result = await sdk.raw().get("https://demo.accelbyte.io/slow").with_timeout(0.5).execute()
    assert result.is_err()
    await sdk.close()


async def test_service_urls_override_rest_base(respx_mock):
    route = respx_mock.get("https://iam.internal/v3/public/ping").mock(return_value=httpx.Response(200))
    other = respx_mock.get("https://demo.accelbyte.io/basic/v1/x").mock(return_value=httpx.Response(200))
    sdk = AccelByteSDK(**REQ, service_urls={"iam": "https://iam.internal/"}, debugger=NoOpDebugger())
    assert (await sdk.raw().get(sdk.config.base_url() + "/iam/v3/public/ping").execute()).is_ok()
    assert (await sdk.raw().get(sdk.config.base_url() + "/basic/v1/x").execute()).is_ok()
    assert route.call_count == 1 and other.call_count == 1
    await sdk.close()


async def test_without_cache_never_reads_or_stores_but_others_still_cache(respx_mock):
    route = respx_mock.get("https://demo.accelbyte.io/f").mock(
        return_value=httpx.Response(200, headers={"Cache-Control": "max-age=60"}, content=b"v1"))
    sdk = AccelByteSDK(**REQ, http_enable_cache=True, debugger=NoOpDebugger())
    for _ in range(2):
        await sdk.raw().get("https://demo.accelbyte.io/f").without_cache().execute()
    assert route.call_count == 2  # opt-out always hits the network
    await sdk.raw().get("https://demo.accelbyte.io/f").execute()
    await sdk.raw().get("https://demo.accelbyte.io/f").execute()
    assert route.call_count == 3  # nothing was stored by the opt-out; ordinary requests still cache
    respx_mock.get("https://demo.accelbyte.io/f").mock(
        return_value=httpx.Response(200, headers={"Cache-Control": "max-age=60"}, content=b"v2"))
    r = await sdk.raw().get("https://demo.accelbyte.io/f").without_cache().execute()
    assert r.ok.body == b"v2"  # ignores a cached entry
    await sdk.close()


async def test_without_cache_write_does_not_clear_cache(respx_mock):
    cached = respx_mock.get("https://demo.accelbyte.io/c").mock(return_value=httpx.Response(200, content=b"a"))
    respx_mock.post("https://demo.accelbyte.io/c").mock(return_value=httpx.Response(200))
    sdk = AccelByteSDK(**REQ, http_enable_cache=True, debugger=NoOpDebugger())
    await sdk.raw().get("https://demo.accelbyte.io/c").execute()
    await sdk.raw().post("https://demo.accelbyte.io/c").without_cache().execute()
    await sdk.raw().get("https://demo.accelbyte.io/c").execute()
    assert cached.call_count == 1
    await sdk.close()
