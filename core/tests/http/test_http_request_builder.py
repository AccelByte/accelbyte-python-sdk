# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import base64
import httpx
import pytest
from unittest.mock import AsyncMock, MagicMock
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.cache.noop_cache import NoOpCache
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache
from accelbyte_sdk.core.retry.no_retry import NoRetry
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.sdk_options import SdkOptions
from accelbyte_sdk.core.version import user_agent


def _mock_config():
    config = MagicMock()
    config.base_url.return_value = "https://base.example.com"
    config.service_url.return_value = None
    config.options.return_value = SdkOptions(flight_id="", trace_id_enabled=False)
    return config


def make_builder(respx_mock=None, status=200, body=b"ok"):
    if respx_mock is not None:
        respx_mock.get("https://api.example.com/ping").mock(
            return_value=httpx.Response(status, content=body)
        )
    http = DefaultHttpClient()
    return HttpRequestBuilder(
        http_client=http,
        credential_manager=None,
        config=None,
        cache=NoOpCache(),
        debugger=NoOpDebugger(),
    )


async def test_builder_get_returns_response(respx_mock):
    respx_mock.get("https://api.example.com/ping").mock(return_value=httpx.Response(200, content=b"pong"))
    builder = make_builder()
    result = await builder.get("https://api.example.com/ping").execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert result.ok.body == b"pong"


async def test_builder_path_param_substitution(respx_mock):
    respx_mock.get("https://api.example.com/users/alice").mock(return_value=httpx.Response(200, content=b"user"))
    builder = make_builder()
    result = await (
        builder
        .get("https://api.example.com/users/{userId}")
        .with_path_param("userId", "alice")
        .execute()
    )
    assert result.is_ok()


async def test_builder_query_param(respx_mock):
    respx_mock.get("https://api.example.com/search", params={"q": "foo"}).mock(
        return_value=httpx.Response(200, content=b"results")
    )
    builder = make_builder()
    result = await (
        builder
        .get("https://api.example.com/search")
        .with_query_param("q", "foo")
        .execute()
    )
    assert result.is_ok()


@pytest.mark.parametrize("setup", [
    lambda b: b.get("https://api.example.com/users/{userId}").with_path_param("userId", None),
    lambda b: b.get("https://api.example.com/search").with_query_param("q", None),
    lambda b: b.post("https://api.example.com/token").with_form_data({"grant_type": None}),
])
async def test_builder_rejects_none_param_without_sending(respx_mock, setup):
    route = respx_mock.route().mock(return_value=httpx.Response(200))
    result = await setup(make_builder()).execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.CONFIG_ERROR
    assert not route.called


async def test_builder_formats_param_values(respx_mock):
    route = respx_mock.get("https://api.example.com/users/true").mock(return_value=httpx.Response(200))
    result = await (
        make_builder()
        .get("https://api.example.com/users/{flag}")
        .with_path_param("flag", True)
        .with_query_param("ids", ["a", "b"])
        .with_query_param("limit", 20)
        .execute()
    )
    assert result.is_ok()
    assert route.calls.last.request.url.query == b"ids=a%2Cb&limit=20"


async def test_builder_formats_form_values(respx_mock):
    route = respx_mock.post("https://api.example.com/token").mock(return_value=httpx.Response(200))
    result = await (
        make_builder()
        .post("https://api.example.com/token")
        .with_form_data({"extend": False, "scope": ["a", "b"]})
        .execute()
    )
    assert result.is_ok()
    assert route.calls.last.request.content == b"extend=false&scope=a%2Cb"


async def test_builder_does_not_branch_on_4xx(respx_mock):
    respx_mock.get("https://api.example.com/forbidden").mock(return_value=httpx.Response(403, content=b"denied"))
    builder = make_builder()
    result = await builder.get("https://api.example.com/forbidden").execute()
    assert result.is_ok()
    assert result.ok.status_code == 403


async def test_builder_does_not_branch_on_5xx(respx_mock):
    respx_mock.get("https://api.example.com/error").mock(return_value=httpx.Response(500, content=b"oops"))
    builder = make_builder()
    result = await builder.get("https://api.example.com/error").execute()
    assert result.is_ok()
    assert result.ok.status_code == 500


async def test_builder_with_bearer_token(respx_mock):
    respx_mock.get("https://api.example.com/me").mock(return_value=httpx.Response(200, content=b"me"))
    cred = AsyncMock()
    cred.get_valid_token = AsyncMock(return_value=Result.success("mytoken"))
    http = DefaultHttpClient()
    builder = HttpRequestBuilder(
        http_client=http,
        credential_manager=cred,
        config=None,
        cache=NoOpCache(),
        debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/me").with_bearer_token().execute()
    assert result.is_ok()
    cred.get_valid_token.assert_called_once()


async def test_builder_retries_on_5xx(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    call_count = 0

    def handler(request):
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            return httpx.Response(500, content=b"err")
        return httpx.Response(200, content=b"ok")

    respx_mock.get("https://api.example.com/flaky").mock(side_effect=handler)
    http = DefaultHttpClient()
    builder = HttpRequestBuilder(
        http_client=http,
        credential_manager=None,
        config=None,
        cache=NoOpCache(),
        debugger=NoOpDebugger(),
    )
    policy = ExponentialRetry(max_attempts=3, base_delay=0.001, cap=1.0, multiplier=2.0, jitter=0.0)
    result = await builder.get("https://api.example.com/flaky").with_retry(policy).execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert call_count == 3


async def test_builder_does_not_retry_post_on_5xx_by_default(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    route = respx_mock.post("https://api.example.com/orders").mock(return_value=httpx.Response(503))
    builder = make_builder()
    policy = ExponentialRetry(max_attempts=3, base_delay=0.001, cap=1.0, jitter=0.0)
    result = await builder.post("https://api.example.com/orders").with_retry(policy).execute()
    assert result.is_ok()
    assert result.ok.status_code == 503
    assert route.call_count == 1


async def test_builder_retries_post_on_5xx_when_marked_idempotent(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    route = respx_mock.post("https://api.example.com/search").mock(
        side_effect=[httpx.Response(503), httpx.Response(200, content=b"ok")]
    )
    builder = make_builder()
    policy = ExponentialRetry(max_attempts=3, base_delay=0.001, cap=1.0, jitter=0.0)
    result = await (
        builder.post("https://api.example.com/search")
        .with_retry(policy).with_retry_non_idempotent()
        .execute()
    )
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert route.call_count == 2


# ---------------------------------------------------------------------------
# Cache tests
# ---------------------------------------------------------------------------

async def test_cache_hit_avoids_second_http_call(respx_mock):
    call_count = 0

    def handler(request):
        nonlocal call_count
        call_count += 1
        return httpx.Response(200, content=b"data")

    respx_mock.get("https://api.example.com/resource").mock(side_effect=handler)
    http = DefaultHttpClient()
    cache = InMemoryCache()
    builder = HttpRequestBuilder(
        http_client=http, credential_manager=None, config=None,
        cache=cache, debugger=NoOpDebugger(),
    )
    b = builder.get("https://api.example.com/resource").with_cache(60.0)
    r1 = await b.execute()
    r2 = await b.execute()
    assert r1.is_ok() and r2.is_ok()
    assert r1.ok.body == b"data"
    assert r2.ok.body == b"data"
    assert call_count == 1  # second call served from cache


async def test_cache_keyed_separately_per_auth_identity(respx_mock):
    """Two different bearer tokens must not share a cache entry."""
    respx_mock.get("https://api.example.com/me").mock(
        return_value=httpx.Response(200, content=b"user-data")
    )
    http = DefaultHttpClient()
    cache = InMemoryCache()

    def make_cred(token: str):
        cred = AsyncMock()
        cred.get_valid_token = AsyncMock(return_value=Result.success(token))
        return cred

    cred_a = make_cred("token-alice")
    cred_b = make_cred("token-bob")

    builder_a = HttpRequestBuilder(
        http_client=http, credential_manager=cred_a, config=None,
        cache=cache, debugger=NoOpDebugger(),
    )
    builder_b = HttpRequestBuilder(
        http_client=http, credential_manager=cred_b, config=None,
        cache=cache, debugger=NoOpDebugger(),
    )

    r_a = await builder_a.get("https://api.example.com/me").with_bearer_token().with_cache(60.0).execute()
    r_b = await builder_b.get("https://api.example.com/me").with_bearer_token().with_cache(60.0).execute()

    assert r_a.is_ok() and r_b.is_ok()
    # Both must have fetched their token (no cross-caller cache hit)
    cred_a.get_valid_token.assert_called_once()
    cred_b.get_valid_token.assert_called_once()
    # Two distinct keys must be in the cache
    assert await cache.size() == 2


@pytest.mark.parametrize("status", [301, 403, 404, 500, 503])
async def test_non_2xx_response_is_not_cached(respx_mock, status):
    route = respx_mock.get("https://api.example.com/resource").mock(
        return_value=httpx.Response(status, content=b"nope")
    )
    cache = InMemoryCache()
    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=None, config=None,
        cache=cache, debugger=NoOpDebugger(),
    )
    b = builder.get("https://api.example.com/resource").with_cache(60.0).with_retry(NoRetry())
    await b.execute()
    await b.execute()
    assert await cache.size() == 0
    assert route.call_count == 2


async def test_5xx_that_exhausts_retries_is_not_cached(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    respx_mock.get("https://api.example.com/resource").mock(return_value=httpx.Response(500))
    cache = InMemoryCache()
    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=None, config=None,
        cache=cache, debugger=NoOpDebugger(),
    )
    policy = ExponentialRetry(max_attempts=2, base_delay=0.001, jitter=0.0)
    result = await builder.get("https://api.example.com/resource").with_retry(policy).with_cache(60.0).execute()
    assert result.ok.status_code == 500
    assert await cache.size() == 0


# ---------------------------------------------------------------------------
# Missing auth dependency tests
# ---------------------------------------------------------------------------

async def test_bearer_without_credential_manager_fails_with_config_error(respx_mock):
    from accelbyte_sdk.core.types.enums import ErrorKind
    route = respx_mock.get("https://api.example.com/me").mock(return_value=httpx.Response(200))
    builder = make_builder()
    result = await builder.get("https://api.example.com/me").with_bearer_token().execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.CONFIG_ERROR
    assert route.call_count == 0


async def test_basic_auth_without_config_fails_with_config_error(respx_mock):
    from accelbyte_sdk.core.types.enums import ErrorKind
    route = respx_mock.post("https://api.example.com/token").mock(return_value=httpx.Response(200))
    builder = make_builder()
    result = await builder.post("https://api.example.com/token").with_basic_auth().execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.CONFIG_ERROR
    assert route.call_count == 0


async def test_bearer_and_basic_together_fails_with_config_error(respx_mock):
    from accelbyte_sdk.core.types.enums import ErrorKind
    route = respx_mock.get("https://api.example.com/me").mock(return_value=httpx.Response(200))
    cred = AsyncMock()
    cred.get_valid_token = AsyncMock(return_value=Result.success("tok"))
    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=cred, config=_mock_config(),
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/me").with_bearer_token().with_basic_auth().execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.CONFIG_ERROR
    assert route.call_count == 0


# ---------------------------------------------------------------------------
# Basic auth tests
# ---------------------------------------------------------------------------

async def test_builder_with_basic_auth_sends_correct_header(respx_mock):
    sent_headers: dict = {}

    def handler(request):
        sent_headers.update(dict(request.headers))
        return httpx.Response(200, content=b"ok")

    respx_mock.post("https://api.example.com/token").mock(side_effect=handler)

    config = _mock_config()
    config.client_id.return_value = "myclientid"
    config.client_secret.return_value = "mysecret"
    config.sdk_version.return_value = "0.0.0"
    config.app_name.return_value = "test"
    config.options.return_value = SdkOptions(flight_id="", trace_id_enabled=False)

    http = DefaultHttpClient()
    builder = HttpRequestBuilder(
        http_client=http, credential_manager=None, config=config,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.post("https://api.example.com/token").with_basic_auth().execute()
    assert result.is_ok()
    expected = "Basic " + base64.b64encode(b"myclientid:mysecret").decode("ascii")
    assert sent_headers.get("authorization") == expected


# ---------------------------------------------------------------------------
# User-Agent tests
# ---------------------------------------------------------------------------

async def test_builder_sets_default_user_agent(respx_mock):
    sent_headers: dict = {}

    def handler(request):
        sent_headers.update(dict(request.headers))
        return httpx.Response(200, content=b"ok")

    respx_mock.get("https://api.example.com/ua").mock(side_effect=handler)

    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=None, config=None,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/ua").execute()
    assert result.is_ok()
    assert sent_headers.get("user-agent") == user_agent()


async def test_builder_preserves_caller_user_agent(respx_mock):
    sent_headers: dict = {}

    def handler(request):
        sent_headers.update(dict(request.headers))
        return httpx.Response(200, content=b"ok")

    respx_mock.get("https://api.example.com/ua").mock(side_effect=handler)

    config = _mock_config()
    config.app_name.return_value = "MyGame"
    config.options.return_value = SdkOptions(flight_id="", trace_id_enabled=False)

    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=None, config=config,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/ua").with_header("User-Agent", "custom/1.0").execute()
    assert result.is_ok()
    assert sent_headers.get("user-agent") == "custom/1.0"


# ---------------------------------------------------------------------------
# 401 bearer-refresh tests
# ---------------------------------------------------------------------------

async def test_401_triggers_on_bearer_rejected_and_retries_once(respx_mock):
    call_count = 0

    def handler(request):
        nonlocal call_count
        call_count += 1
        if call_count == 1:
            return httpx.Response(401, content=b"unauthorized")
        return httpx.Response(200, content=b"ok")

    respx_mock.get("https://api.example.com/secure").mock(side_effect=handler)

    cred = AsyncMock()
    cred.get_valid_token = AsyncMock(return_value=Result.success("refreshed-token"))
    cred.on_bearer_rejected = AsyncMock()

    http = DefaultHttpClient()
    builder = HttpRequestBuilder(
        http_client=http, credential_manager=cred, config=None,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/secure").with_bearer_token().execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert call_count == 2
    cred.on_bearer_rejected.assert_called_once()


async def test_second_401_after_refresh_does_not_retry_again(respx_mock):
    respx_mock.get("https://api.example.com/secure").mock(
        return_value=httpx.Response(401, content=b"unauthorized")
    )

    cred = AsyncMock()
    cred.get_valid_token = AsyncMock(return_value=Result.success("refreshed-token"))
    cred.on_bearer_rejected = AsyncMock()

    http = DefaultHttpClient()
    builder = HttpRequestBuilder(
        http_client=http, credential_manager=cred, config=None,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/secure").with_bearer_token().execute()
    # Should get the 401 back, not loop forever
    assert result.is_ok()
    assert result.ok.status_code == 401
    cred.on_bearer_rejected.assert_called_once()  # only one refresh attempt


async def test_failed_refresh_after_401_returns_refresh_error(respx_mock):
    from accelbyte_sdk.core.types.enums import ErrorKind
    from accelbyte_sdk.core.types.error_context import ErrorContext
    route = respx_mock.get("https://api.example.com/secure").mock(
        return_value=httpx.Response(401, content=b"unauthorized")
    )
    refresh_error = ErrorContext(kind=ErrorKind.NETWORK_UNREACHABLE, message="refresh failed")

    cred = AsyncMock()
    cred.get_valid_token = AsyncMock(side_effect=[
        Result.success("stale-token"),
        Result.failure(refresh_error),
    ])
    cred.on_bearer_rejected = AsyncMock()

    builder = HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=cred, config=None,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )
    result = await builder.get("https://api.example.com/secure").with_bearer_token().execute()
    assert result.is_err()
    assert result.err is refresh_error
    assert route.call_count == 1  # stale token is not resent


# ---------------------------------------------------------------------------
# Retry loop: 3 retries after the first try, 4xx never retried
# ---------------------------------------------------------------------------

async def test_builder_default_policy_makes_first_try_plus_three_retries(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    route = respx_mock.get("https://api.example.com/down").mock(return_value=httpx.Response(503))
    policy = ExponentialRetry(base_delay=0.001, jitter=0.0)
    result = await make_builder().get("https://api.example.com/down").with_retry(policy).execute()
    assert result.ok.status_code == 503
    assert route.call_count == 4


async def test_builder_does_not_retry_429(respx_mock):
    from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
    route = respx_mock.get("https://api.example.com/busy").mock(return_value=httpx.Response(429))
    policy = ExponentialRetry(base_delay=0.001, jitter=0.0)
    result = await make_builder().get("https://api.example.com/busy").with_retry(policy).execute()
    assert result.ok.status_code == 429
    assert route.call_count == 1


# ---------------------------------------------------------------------------
# Retry on by default (reference policy) and trace id format
# ---------------------------------------------------------------------------

import asyncio
import re

from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.types.sdk_options import RetryOptions

TRACE_RE = re.compile(r"^Root=1-[0-9a-f]{8}-[0-9a-f]{24}$")
URL = "https://api.example.com/r"


@pytest.fixture
def sleeps(monkeypatch):
    recorded: list[float] = []

    async def fake_sleep(delay):
        recorded.append(delay)

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)
    return recorded


def _cfg(**opts):
    config = _mock_config()
    config.options.return_value = SdkOptions(flight_id="", trace_id_enabled=False, **opts)
    return config


def _builder(config=None, client=None):
    return HttpRequestBuilder(
        http_client=client or DefaultHttpClient(), credential_manager=None, config=config,
        cache=NoOpCache(), debugger=NoOpDebugger(),
    )


async def test_default_builder_retries_without_with_retry(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    result = await _builder().get(URL).execute()
    assert result.ok.status_code == 503
    assert route.call_count == 4
    assert len(sleeps) == 3


async def test_config_builder_retries_by_default(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(502))
    await _builder(_cfg()).get(URL).execute()
    assert route.call_count == 4


async def test_retry_max_zero_disables_retry(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _builder(_cfg(retry=RetryOptions(max=0))).get(URL).execute()
    assert route.call_count == 1


async def test_with_retry_overrides_default(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _builder().get(URL).with_retry(NoRetry()).execute()
    assert route.call_count == 1


async def test_5xx_then_success(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=[
        httpx.Response(500), httpx.Response(504), httpx.Response(200, content=b"ok"),
    ])
    result = await _builder().get(URL).execute()
    assert result.ok.status_code == 200
    assert route.call_count == 3


@pytest.mark.parametrize("status", [400, 401, 404, 429, 501])
async def test_non_retriable_statuses_not_retried(respx_mock, sleeps, status):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(status))
    await _builder().get(URL).execute()
    assert route.call_count == 1


@pytest.mark.parametrize("method", ["get"])
async def test_default_methods_retried(respx_mock, sleeps, method):
    route = respx_mock.route(method=method.upper(), url=URL).mock(return_value=httpx.Response(503))
    await getattr(_builder(), method)(URL).execute()
    assert route.call_count == 4


@pytest.mark.parametrize("method", ["put", "delete", "post", "patch"])
async def test_writes_not_retried_unless_idempotent(respx_mock, sleeps, method):
    route = respx_mock.route(method=method.upper(), url=URL).mock(return_value=httpx.Response(503))
    await getattr(_builder(), method)(URL).execute()
    assert route.call_count == 1
    await getattr(_builder(), method)(URL).with_retry_non_idempotent().execute()
    assert route.call_count == 1 + 4


async def test_post_connect_error_not_retried_by_default(respx_mock, sleeps):
    route = respx_mock.post(URL).mock(side_effect=httpx.ConnectError("refused"))
    result = await _builder().post(URL).execute()
    assert result.is_err()
    assert route.call_count == 1
    assert sleeps == []


async def test_patch_connect_timeout_not_retried_by_default(respx_mock, sleeps):
    route = respx_mock.patch(URL).mock(side_effect=httpx.ConnectTimeout("timeout"))
    result = await _builder().patch(URL).execute()
    assert result.is_err()
    assert route.call_count == 1


async def test_post_connect_error_retried_when_idempotent(respx_mock, sleeps):
    route = respx_mock.post(URL).mock(side_effect=[
        httpx.ConnectError("refused"), httpx.Response(200, content=b"ok"),
    ])
    result = await _builder().post(URL).with_retry_non_idempotent().execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert route.call_count == 2


async def test_get_connect_error_still_retried(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=[
        httpx.ConnectError("refused"), httpx.ConnectTimeout("timeout"),
        httpx.Response(200, content=b"ok"),
    ])
    result = await _builder().get(URL).execute()
    assert result.is_ok()
    assert result.ok.status_code == 200
    assert route.call_count == 3


async def test_cancellation_not_retried():
    class CancellingClient:
        calls = 0

        async def send(self, request):
            CancellingClient.calls += 1
            raise asyncio.CancelledError()

    with pytest.raises(asyncio.CancelledError):
        await _builder(client=CancellingClient()).get(URL).execute()
    assert CancellingClient.calls == 1


def test_delay_never_exceeds_cap():
    policy = ExponentialRetry(max_attempts=50, base_delay=10.0, cap=30.0, jitter=0.25)
    for attempt in range(1, 40):
        for _ in range(50):
            assert policy._delay(attempt) <= 30.0
    # Jitter applied first, then cap: a large attempt sits exactly on the cap.
    assert policy._delay(30) == 30.0


def test_default_delays_follow_reference_policy():
    policy = ExponentialRetry()
    for attempt, nominal in ((1, 1.0), (2, 2.0), (3, 4.0)):
        d = policy._delay(attempt)
        assert nominal * 0.75 <= d <= nominal * 1.25


async def test_trace_id_format_and_shared_across_retries(respx_mock, sleeps):
    seen: list[str] = []

    def handler(request):
        seen.append(request.headers["X-Amzn-Trace-Id"])
        return httpx.Response(503)

    respx_mock.get(URL).mock(side_effect=handler)
    config = _mock_config()
    config.options.return_value = SdkOptions(flight_id="", trace_id_enabled=True)
    await _builder(config).get(URL).execute()
    assert len(seen) == 4
    assert TRACE_RE.match(seen[0])
    assert len(set(seen)) == 1


async def test_trace_id_version_option(respx_mock):
    seen: list[str] = []
    respx_mock.get(URL).mock(side_effect=lambda r: (seen.append(r.headers["X-Amzn-Trace-Id"]), httpx.Response(200))[1])
    config = _mock_config()
    config.options.return_value = SdkOptions(flight_id="", trace_id_version="2")
    await _builder(config).get(URL).execute()
    assert seen[0].startswith("Root=2-")


async def test_caller_trace_and_flight_headers_preserved(respx_mock):
    seen: dict = {}

    def handler(request):
        seen.update(request.headers)
        return httpx.Response(200)

    respx_mock.get(URL).mock(side_effect=handler)
    config = _mock_config()
    config.options.return_value = SdkOptions(flight_id="sdk-flight", trace_id_enabled=True)
    await _builder(config).get(URL).with_header("x-amzn-trace-id", "mine").with_header("X-Flight-Id", "mine-f").execute()
    assert seen["x-amzn-trace-id"] == "mine"
    assert seen["x-flight-id"] == "mine-f"


def _sent_content_type(route):
    return route.calls.last.request.headers.get("content-type")


@pytest.mark.parametrize("method", ["post", "put", "patch"])
async def test_bodiless_write_defaults_content_type_json(respx_mock, method):
    route = respx_mock.route(method=method.upper(), url="https://api.example.com/w").mock(
        return_value=httpx.Response(204)
    )
    builder = getattr(make_builder(), method)("https://api.example.com/w")
    result = await builder.execute()
    assert result.is_ok()
    assert _sent_content_type(route) == "application/json"
    assert route.calls.last.request.content == b""


@pytest.mark.parametrize("method", ["get", "delete"])
async def test_bodiless_get_delete_send_no_content_type(respx_mock, method):
    route = respx_mock.route(method=method.upper(), url="https://api.example.com/w").mock(
        return_value=httpx.Response(204)
    )
    result = await getattr(make_builder(), method)("https://api.example.com/w").execute()
    assert result.is_ok()
    assert _sent_content_type(route) is None


async def test_bodiless_write_caller_content_type_wins(respx_mock):
    route = respx_mock.post("https://api.example.com/w").mock(return_value=httpx.Response(204))
    result = await (
        make_builder().post("https://api.example.com/w").with_header("content-type", "text/plain").execute()
    )
    assert result.is_ok()
    assert _sent_content_type(route) == "text/plain"


async def test_write_with_bodies_keep_their_content_type(respx_mock):
    route = respx_mock.post("https://api.example.com/w").mock(return_value=httpx.Response(204))
    await make_builder().post("https://api.example.com/w").with_json_body({"a": 1}).execute()
    assert _sent_content_type(route) == "application/json"
    await make_builder().post("https://api.example.com/w").with_form_data({"a": "1"}).execute()
    assert _sent_content_type(route) == "application/x-www-form-urlencoded"


def _ns_config(namespace):
    config = _mock_config()
    config.namespace.return_value = namespace
    return config


async def _sent_namespace_headers(respx_mock, builder_fn):
    seen: list = []

    def handler(request):
        seen.append(request.headers.get_list("namespace"))
        return httpx.Response(200)

    respx_mock.get(URL).mock(side_effect=handler)
    await builder_fn().execute()
    return seen[0]


def _ns_builder(config, header=None):
    return HttpRequestBuilder(
        http_client=DefaultHttpClient(), credential_manager=None, config=config,
        cache=NoOpCache(), debugger=NoOpDebugger(), namespace_header=header,
    )


async def test_namespace_header_sent_with_configured_namespace(respx_mock):
    sent = await _sent_namespace_headers(respx_mock, lambda: _ns_builder(_ns_config("my-ns")).get(URL))
    assert sent == ["my-ns"]


async def test_caller_namespace_header_wins_case_insensitive(respx_mock):
    sent = await _sent_namespace_headers(
        respx_mock, lambda: _ns_builder(_ns_config("my-ns")).get(URL).with_header("NAMESPACE", "mine")
    )
    assert sent == ["mine"]


async def test_empty_namespace_sends_no_header(respx_mock):
    sent = await _sent_namespace_headers(respx_mock, lambda: _ns_builder(_ns_config("")).get(URL))
    assert sent == []


async def test_runtime_namespace_overrides_configured_and_reverts(respx_mock):
    from accelbyte_sdk.core.types.namespace_header import NamespaceHeader

    header = NamespaceHeader()
    config = _ns_config("my-ns")
    header.set("other-ns")
    assert await _sent_namespace_headers(respx_mock, lambda: _ns_builder(config, header).get(URL)) == ["other-ns"]
    header.set(None)
    respx_mock.reset()
    assert await _sent_namespace_headers(respx_mock, lambda: _ns_builder(config, header).get(URL)) == ["my-ns"]


# Transport retry follows ErrorKind: config / parse / unknown errors are never retried.
async def test_get_timeout_retried(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=[
        httpx.ReadTimeout("slow"), httpx.Response(200, content=b"ok"),
    ])
    result = await _builder().get(URL).execute()
    assert result.is_ok()
    assert route.call_count == 2


async def test_get_connect_error_retried_then_success(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=[
        httpx.ConnectError("refused"), httpx.Response(200, content=b"ok"),
    ])
    result = await _builder().get(URL).execute()
    assert result.is_ok()
    assert route.call_count == 2


async def test_get_value_error_not_retried(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=ValueError("bad value"))
    result = await _builder().get(URL).execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.PARSE_ERROR
    assert route.call_count == 1
    assert sleeps == []


async def test_get_invalid_url_error_not_retried(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(side_effect=httpx.InvalidURL("bad url"))
    result = await _builder().get(URL).execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.CONFIG_ERROR
    assert route.call_count == 1
    assert sleeps == []


async def test_post_timeout_not_retried_by_default(respx_mock, sleeps):
    route = respx_mock.post(URL).mock(side_effect=httpx.ReadTimeout("slow"))
    result = await _builder().post(URL).execute()
    assert result.is_err()
    assert result.err.kind() == ErrorKind.TIMEOUT
    assert route.call_count == 1
    assert sleeps == []
