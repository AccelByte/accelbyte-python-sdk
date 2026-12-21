# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.retry.no_retry import NoRetry
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.retry.linear_retry import LinearRetry


def make_req() -> HttpRequest:
    return HttpRequest(method="GET", url="https://example.com")


def make_resp(status: int) -> HttpResponse:
    return HttpResponse(status_code=status)


def test_no_retry_never_retries():
    policy = NoRetry()
    retry, delay = policy.should_retry(make_req(), 0, make_resp(500), None)
    assert retry is False
    assert delay == 0.0


def test_exponential_retries_on_5xx():
    policy = ExponentialRetry(max_attempts=3, base_delay=0.1, cap=30.0, multiplier=2.0, jitter=0.0)
    retry, delay = policy.should_retry(make_req(), 1, make_resp(500), None)
    assert retry is True
    assert delay == 0.1


def test_exponential_no_retry_on_4xx():
    policy = ExponentialRetry(max_attempts=3, base_delay=0.1, cap=30.0, multiplier=2.0, jitter=0.0)
    retry, delay = policy.should_retry(make_req(), 0, make_resp(400), None)
    assert retry is False


def test_exponential_no_retry_on_429():
    policy = ExponentialRetry(max_attempts=3, base_delay=0.1, cap=30.0, multiplier=2.0, jitter=0.0)
    retry, delay = policy.should_retry(make_req(), 1, make_resp(429), None)
    assert retry is False


def test_exponential_stops_after_max_attempts():
    policy = ExponentialRetry(max_attempts=3, base_delay=0.1, cap=30.0, multiplier=2.0, jitter=0.0)
    # 3 retries after the first try: failures 1..3 retry, failure 4 does not.
    assert policy.should_retry(make_req(), 3, make_resp(500), None)[0] is True
    assert policy.should_retry(make_req(), 4, make_resp(500), None)[0] is False


def test_exponential_retries_on_transport_error():
    policy = ExponentialRetry(max_attempts=3, base_delay=0.1, cap=30.0, multiplier=2.0, jitter=0.0)
    retry, delay = policy.should_retry(make_req(), 1, None, ConnectionError("timeout"))
    assert retry is True


def test_exponential_delay_grows():
    policy = ExponentialRetry(max_attempts=5, base_delay=1.0, cap=30.0, multiplier=2.0, jitter=0.0)
    _, d0 = policy.should_retry(make_req(), 1, make_resp(500), None)
    _, d1 = policy.should_retry(make_req(), 2, make_resp(500), None)
    _, d2 = policy.should_retry(make_req(), 3, make_resp(500), None)
    assert d0 == 1.0
    assert d1 == 2.0
    assert d2 == 4.0


def test_linear_retry():
    policy = LinearRetry(max_attempts=3, delay=2.0)
    retry, delay = policy.should_retry(make_req(), 0, make_resp(500), None)
    assert retry is True
    assert delay == 2.0


def test_linear_stops_after_max():
    policy = LinearRetry(max_attempts=3, delay=2.0)
    assert policy.should_retry(make_req(), 3, make_resp(500), None)[0] is True
    assert policy.should_retry(make_req(), 4, make_resp(500), None)[0] is False


# ---------------------------------------------------------------------------
# Replay safety: 5xx / transport errors only retried for safe methods or
# requests explicitly marked idempotent. 4xx (429 included) is never retried.
# attempt is 1-based (1 = after the first failure).
# ---------------------------------------------------------------------------

POLICIES = [
    pytest.param(lambda: ExponentialRetry(max_attempts=3, jitter=0.0), id="exponential"),
    pytest.param(lambda: LinearRetry(max_attempts=3), id="linear"),
]
UNSAFE_METHODS = ["PUT", "DELETE", "POST", "PATCH"]
SAFE_METHODS = ["GET", "HEAD", "OPTIONS"]
AMBIGUOUS_STATUSES = [500, 502, 503, 504]


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", SAFE_METHODS)
@pytest.mark.parametrize("status", AMBIGUOUS_STATUSES)
def test_safe_method_retried_on_ambiguous_status(make_policy, method, status):
    req = HttpRequest(method=method, url="https://example.com")
    retry, _ = make_policy().should_retry(req, 1, make_resp(status), None)
    assert retry is True


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", UNSAFE_METHODS + SAFE_METHODS)
def test_429_not_retried_for_any_method(make_policy, method):
    req = HttpRequest(method=method, url="https://example.com")
    retry, _ = make_policy().should_retry(req, 1, make_resp(429), None)
    assert retry is False


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", UNSAFE_METHODS)
def test_idempotent_request_retried_on_ambiguous_status(make_policy, method):
    req = HttpRequest(method=method, url="https://example.com", retry_non_idempotent=True)
    retry, _ = make_policy().should_retry(req, 1, make_resp(503), None)
    assert retry is True


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", UNSAFE_METHODS)
def test_idempotent_request_retried_on_transport_error(make_policy, method):
    req = HttpRequest(method=method, url="https://example.com", retry_non_idempotent=True)
    retry, _ = make_policy().should_retry(req, 1, None, TimeoutError("read timeout"))
    assert retry is True


def test_safe_method_matching_is_case_insensitive():
    req = HttpRequest(method="get", url="https://example.com")
    retry, _ = ExponentialRetry(jitter=0.0).should_retry(req, 1, make_resp(500), None)
    assert retry is True


def test_exponential_default_backoff_matches_other_accelbyte_sdks():
    # Swappable-Interfaces section 4: 1s base, doubling, 30s cap.
    policy = ExponentialRetry(max_attempts=20, jitter=0.0)
    delays = [policy.should_retry(make_req(), a, make_resp(503), None)[1] for a in range(1, 11)]
    assert delays == pytest.approx([1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0, 30.0, 30.0, 30.0])


def test_exponential_default_jitter_is_25_percent():
    policy = ExponentialRetry(max_attempts=3)
    delays = [policy.should_retry(make_req(), 1, make_resp(503), None)[1] for _ in range(200)]
    assert all(0.75 <= d <= 1.25 for d in delays)
    assert max(delays) - min(delays) > 0.2


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", UNSAFE_METHODS)
@pytest.mark.parametrize("exc_name", ["ConnectError", "ConnectTimeout"])
def test_connect_failure_retried_for_unsafe_method_when_idempotent(make_policy, method, exc_name):
    import httpx
    exc = getattr(httpx, exc_name)("refused")
    req = HttpRequest(method=method, url="https://example.com", retry_non_idempotent=True)
    retry, _ = make_policy().should_retry(req, 1, None, exc)
    assert retry is True


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("method", SAFE_METHODS)
def test_connect_failure_retried_for_safe_method(make_policy, method):
    import httpx
    req = HttpRequest(method=method, url="https://example.com")
    retry, _ = make_policy().should_retry(req, 1, None, httpx.ConnectError("refused"))
    assert retry is True


def test_retry_options_default_base_delay_is_one_second():
    from accelbyte_sdk.core.config import InMemorySettings
    from accelbyte_sdk.core.types.sdk_options import RetryOptions
    assert RetryOptions().base_delay == 1.0
    cfg = InMemorySettings(base_url="https://x", client_id="a", client_secret="b", namespace="n")
    assert cfg.options().retry.base_delay == 1.0


# ---------------------------------------------------------------------------
# Transport retry is decided by ErrorKind: only TIMEOUT and NETWORK_UNREACHABLE
# retry. Config, parse, unknown and cancellation errors never retry, even for GET.
# ---------------------------------------------------------------------------

import asyncio

import httpx

RETRIABLE_TRANSPORT_ERRORS = [
    pytest.param(httpx.ConnectTimeout("connect timeout"), id="httpx-connect-timeout"),
    pytest.param(httpx.ReadTimeout("read timeout"), id="httpx-read-timeout"),
    pytest.param(TimeoutError("timeout"), id="builtin-timeout"),
    pytest.param(httpx.ConnectError("refused"), id="httpx-connect-error"),
    pytest.param(ConnectionError("reset"), id="builtin-connection-error"),
]
NON_RETRIABLE_ERRORS = [
    pytest.param(httpx.InvalidURL("bad url"), id="invalid-url"),
    pytest.param(httpx.UnsupportedProtocol("ftp://x"), id="unsupported-protocol"),
    pytest.param(ValueError("bad value"), id="value-error"),
    pytest.param(UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid"), id="unicode-error"),
    pytest.param(RuntimeError("boom"), id="unknown-error"),
    pytest.param(asyncio.CancelledError(), id="cancelled"),
    pytest.param(KeyboardInterrupt(), id="keyboard-interrupt"),
]


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("exc", RETRIABLE_TRANSPORT_ERRORS)
def test_get_retries_timeout_and_network_errors(make_policy, exc):
    req = HttpRequest(method="GET", url="https://example.com")
    retry, _ = make_policy().should_retry(req, 1, None, exc)
    assert retry is True


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("exc", NON_RETRIABLE_ERRORS)
def test_get_does_not_retry_non_transport_errors(make_policy, exc):
    req = HttpRequest(method="GET", url="https://example.com")
    retry, _ = make_policy().should_retry(req, 1, None, exc)
    assert retry is False


@pytest.mark.parametrize("make_policy", POLICIES)
@pytest.mark.parametrize("exc", RETRIABLE_TRANSPORT_ERRORS)
def test_post_timeout_and_network_errors_retried_when_idempotent(make_policy, exc):
    req = HttpRequest(method="POST", url="https://example.com", retry_non_idempotent=True)
    retry, _ = make_policy().should_retry(req, 1, None, exc)
    assert retry is True


def test_cancelled_error_never_retried_even_for_get():
    req = HttpRequest(method="GET", url="https://example.com")
    retry, _ = ExponentialRetry(jitter=0.0).should_retry(req, 1, None, asyncio.CancelledError())
    assert retry is False
