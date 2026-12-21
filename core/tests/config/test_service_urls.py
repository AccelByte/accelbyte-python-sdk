# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest

from accelbyte_sdk.core.config import InMemorySettings
from accelbyte_sdk.core.config.service_urls import apply_service_url, resolve_service_url

REQ = dict(base_url="https://demo.accelbyte.io", client_id="c", client_secret="s", namespace="ns")


@pytest.mark.parametrize(
    "key,segment",
    [("gametelemetry", "game-telemetry"), ("legal", "agreement"), ("loginqueue", "login-queue")],
)
def test_spec_key_and_path_segment_both_resolve(key, segment):
    by_key = InMemorySettings(**REQ, service_urls={key: "https://x.internal"})
    assert resolve_service_url(by_key, segment) == "https://x.internal"
    assert resolve_service_url(by_key, key) == "https://x.internal"
    by_segment = InMemorySettings(**REQ, service_urls={segment: "https://y.internal"})
    assert resolve_service_url(by_segment, segment) == "https://y.internal"
    assert resolve_service_url(by_segment, key) == "https://y.internal"


def test_unrelated_service_not_matched():
    cfg = InMemorySettings(**REQ, service_urls={"legal": "https://x.internal"})
    assert resolve_service_url(cfg, "iam") is None


@pytest.mark.parametrize(
    "url, expected",
    [
        # path after the service segment is kept
        ("https://demo.accelbyte.io/iam/v3/oauth/token", "https://iam.internal/v3/oauth/token"),
        # no path: the segment ends the URL, result still gets the trailing "/"
        ("https://demo.accelbyte.io/iam", "https://iam.internal/"),
        ("https://demo.accelbyte.io/iam/", "https://iam.internal/"),
        # query only: the service segment ends at "?", the query string is kept
        ("https://demo.accelbyte.io/iam?q=1", "https://iam.internal/?q=1"),
        # path and query
        ("https://demo.accelbyte.io/iam/v3/x?q=1&r=2", "https://iam.internal/v3/x?q=1&r=2"),
        # no match: unchanged
        ("https://demo.accelbyte.io/basic/v1/x?q=1", "https://demo.accelbyte.io/basic/v1/x?q=1"),
        # not under base_url: unchanged
        ("https://other.io/iam?q=1", "https://other.io/iam?q=1"),
    ],
)
def test_apply_service_url_keeps_path_and_query(url, expected):
    cfg = InMemorySettings(**REQ, service_urls={"iam": "https://iam.internal"})
    assert apply_service_url(cfg, url) == expected


def test_apply_service_url_override_trailing_slash_with_query():
    cfg = InMemorySettings(**REQ, service_urls={"iam": "https://iam.internal///"})
    assert apply_service_url(cfg, "https://demo.accelbyte.io/iam?q=1") == "https://iam.internal/?q=1"


async def test_rest_builder_applies_override_for_path_segment(respx_mock):
    import httpx

    from accelbyte_sdk import AccelByteSDK
    from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger

    route = respx_mock.get("https://legal.internal/public/agreements/policies").mock(return_value=httpx.Response(200))
    sdk = AccelByteSDK(
        base_url="https://demo.accelbyte.io", client_id="c", client_secret="s",
        service_urls={"legal": "https://legal.internal"}, debugger=NoOpDebugger(),
    )
    try:
        r = await sdk.raw().get(sdk.config.base_url() + "/agreement/public/agreements/policies").execute()
    finally:
        await sdk.close()
    assert r.is_ok()
    assert route.call_count == 1
