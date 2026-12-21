# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.types import HttpRequest, HttpResponse


def test_http_request_defaults():
    req = HttpRequest(method="GET", url="https://example.com")
    assert req.headers == {}
    assert req.body is None


def test_http_request_with_body():
    req = HttpRequest(method="POST", url="https://example.com", body=b"hello")
    assert req.body == b"hello"


def test_http_response_defaults():
    resp = HttpResponse(status_code=200)
    assert resp.headers == {}
    assert resp.body == b""


def test_http_response_multi_value_headers():
    resp = HttpResponse(status_code=200, headers={"Set-Cookie": ["a=1", "b=2"]})
    assert resp.headers["Set-Cookie"] == ["a=1", "b=2"]
