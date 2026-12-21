# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""A retry policy given to AccelByteSDK(retry=...) replaces the default built from the settings."""
import httpx
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.retry.no_retry import NoRetry

REQ = dict(
    base_url="https://demo.accelbyte.io", client_id="c", client_secret="s",
    http_retry_base_delay_ms=1, http_retry_jitter_factor=0, debugger=NoOpDebugger(),
)
URL = "https://demo.accelbyte.io/x"


class CountingRetry:
    def __init__(self, max_retries: int) -> None:
        self.max_retries = max_retries
        self.calls = 0

    def should_retry(self, req, attempt, resp, err):
        self.calls += 1
        return attempt <= self.max_retries, 0.0


async def _get(sdk, route_status=503, **builder_kwargs):
    try:
        return await sdk.raw().get(URL).execute()
    finally:
        await sdk.close()


async def test_retry_argument_replaces_the_default_policy(respx_mock):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    policy = CountingRetry(1)
    await _get(AccelByteSDK(**REQ, retry=policy))
    assert route.call_count == 2  # first try + 1 retry, not the default 3
    assert policy.calls == 2


async def test_no_retry_argument_disables_retry(respx_mock):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _get(AccelByteSDK(**REQ, retry=NoRetry()))
    assert route.call_count == 1


async def test_retry_argument_wins_over_http_retry_max_zero(respx_mock):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _get(AccelByteSDK(**REQ, http_retry_max=0, retry=CountingRetry(2)))
    assert route.call_count == 3


async def test_retry_none_keeps_the_settings_default(respx_mock):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _get(AccelByteSDK(**REQ, retry=None))
    assert route.call_count == 4  # first try + default 3 retries


async def test_per_request_with_retry_replaces_the_instance_policy(respx_mock):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    sdk = AccelByteSDK(**REQ, retry=CountingRetry(5))
    try:
        await sdk.raw().get(URL).with_retry(NoRetry()).execute()
    finally:
        await sdk.close()
    assert route.call_count == 1


# -- write gate: the loop enforces it, so no policy can retry a write without the request's opt-in ----

async def test_custom_policy_cannot_retry_a_write_without_opt_in(respx_mock):
    for method in ("post", "patch", "put", "delete"):
        route = getattr(respx_mock, method)(URL).mock(return_value=httpx.Response(503))
        policy = CountingRetry(3)
        sdk = AccelByteSDK(**REQ, retry=policy)
        try:
            await getattr(sdk.raw(), method)(URL).execute()
        finally:
            await sdk.close()
        assert route.call_count == 1, method
        assert policy.calls == 0, f"{method}: the loop never asks the policy about a gated write"


async def test_per_request_policy_cannot_bypass_the_gate(respx_mock):
    route = respx_mock.post(URL).mock(return_value=httpx.Response(503))
    sdk = AccelByteSDK(**REQ)
    try:
        await sdk.raw().post(URL).with_retry(CountingRetry(3)).execute()
    finally:
        await sdk.close()
    assert route.call_count == 1


async def test_request_opt_in_lets_a_custom_policy_retry_a_write(respx_mock):
    route = respx_mock.post(URL).mock(return_value=httpx.Response(503))
    sdk = AccelByteSDK(**REQ, retry=CountingRetry(3))
    try:
        await sdk.raw().post(URL).with_retry_non_idempotent().execute()
    finally:
        await sdk.close()
    assert route.call_count == 4


async def test_opt_in_survives_with_retry_in_either_order(respx_mock):
    route = respx_mock.delete(URL).mock(return_value=httpx.Response(503))
    sdk = AccelByteSDK(**REQ)
    try:
        await sdk.raw().delete(URL).with_retry_non_idempotent().with_retry(CountingRetry(2)).execute()
    finally:
        await sdk.close()
    assert route.call_count == 3


# -- conformance audit: end-to-end default policy through AccelByteSDK -------------------------------

import asyncio

import pytest

DEFAULT_REQ = dict(base_url="https://demo.accelbyte.io", client_id="c", client_secret="s", debugger=NoOpDebugger())


@pytest.fixture
def sleeps(monkeypatch):
    recorded: list[float] = []

    async def fake_sleep(delay):
        recorded.append(delay)

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)
    return recorded


async def test_default_policy_delays_are_1_2_4_seconds_within_jitter(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503))
    await _get(AccelByteSDK(**DEFAULT_REQ))
    assert route.call_count == 4
    assert len(sleeps) == 3
    for delay, nominal in zip(sleeps, (1.0, 2.0, 4.0)):
        assert nominal * 0.75 <= delay <= nominal * 1.25 and delay <= 30.0


@pytest.mark.parametrize("status", [500, 502, 503, 504])
async def test_each_retriable_status_is_retried(respx_mock, sleeps, status):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(status))
    await _get(AccelByteSDK(**DEFAULT_REQ))
    assert route.call_count == 4


# the builder has no head()/options(); HEAD and OPTIONS are covered at policy level in tests/retry
@pytest.mark.parametrize("method", ["get"])
async def test_safe_methods_are_retried(respx_mock, sleeps, method):
    route = respx_mock.route(method=method.upper(), url=URL).mock(return_value=httpx.Response(503))
    sdk = AccelByteSDK(**DEFAULT_REQ)
    try:
        await getattr(sdk.raw(), method)(URL).execute()
    finally:
        await sdk.close()
    assert route.call_count == 4


async def test_retry_after_header_is_ignored(respx_mock, sleeps):
    route = respx_mock.get(URL).mock(return_value=httpx.Response(503, headers={"Retry-After": "120"}))
    await _get(AccelByteSDK(**DEFAULT_REQ))
    assert route.call_count == 4
    assert all(d <= 5.0 for d in sleeps)  # 120 s from the header never used


async def test_timeout_is_applied_to_every_attempt(sleeps):
    from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient

    seen: list = []

    class Recording(DefaultHttpClient):
        async def send(self, request):
            seen.append(request.timeout)
            return await super().send(request)

    import respx
    with respx.mock() as router:
        router.get(URL).mock(return_value=httpx.Response(503))
        sdk = AccelByteSDK(**DEFAULT_REQ, http_client=Recording())
        try:
            await sdk.raw().get(URL).with_timeout(7.0).execute()
        finally:
            await sdk.close()
    assert seen == [7.0] * 4
