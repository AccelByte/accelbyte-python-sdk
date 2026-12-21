# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import json

import httpx
import pytest

from accelbyte_sdk.core.errors import error_context_from_exception, error_context_from_response
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, RequestInfo
from accelbyte_sdk.core.types.http_response import HttpResponse


def _req(method: str) -> RequestInfo:
    return RequestInfo(method=method, url="https://x.test/a")


def _status(method: str, status: int) -> ErrorContext:
    return error_context_from_response(_req(method), HttpResponse(status_code=status, headers={}, body=b""))


def _exc(method: str, error: BaseException) -> ErrorContext:
    return error_context_from_exception(_req(method), error)


S = ErrorKind.SERVER_ERROR
C = ErrorKind.CLIENT_ERROR
A = ErrorKind.AUTH_ERROR

STATUS_CASES = [
    ("GET", 500, S, True), ("GET", 502, S, True), ("GET", 503, S, True), ("GET", 504, S, True),
    ("HEAD", 503, S, True), ("OPTIONS", 500, S, True),
    ("GET", 501, S, False), ("GET", 505, S, False), ("GET", 599, S, False),
    ("POST", 503, S, False), ("PUT", 500, S, False), ("DELETE", 502, S, False),
    ("GET", 429, ErrorKind.RATE_LIMITED, False),
    ("GET", 401, A, False), ("GET", 403, A, False),
    ("GET", 400, C, False), ("GET", 404, C, False), ("GET", 409, C, False),
]


@pytest.mark.parametrize("method,status,kind,retryable", STATUS_CASES)
def test_status_conformance(method, status, kind, retryable):
    ctx = _status(method, status)
    assert ctx.kind() is kind
    assert ctx.is_retryable is retryable
    assert ctx.response().status_code == status


EXC_CASES = [
    ("GET", httpx.ReadTimeout("t"), ErrorKind.TIMEOUT, True),
    ("POST", httpx.ReadTimeout("t"), ErrorKind.TIMEOUT, False),
    ("GET", httpx.ConnectError("c"), ErrorKind.NETWORK_UNREACHABLE, True),
    ("HEAD", httpx.ConnectError("c"), ErrorKind.NETWORK_UNREACHABLE, True),
    ("POST", httpx.ConnectError("c"), ErrorKind.NETWORK_UNREACHABLE, False),
    ("GET", ConnectionResetError("reset"), ErrorKind.NETWORK_UNREACHABLE, True),
    ("GET", asyncio.CancelledError(), ErrorKind.CANCELLED, False),
    ("GET", json.JSONDecodeError("bad", "x", 0), ErrorKind.PARSE_ERROR, False),
    ("GET", httpx.InvalidURL("bad"), ErrorKind.CONFIG_ERROR, False),
    ("GET", httpx.UnsupportedProtocol("no scheme"), ErrorKind.CONFIG_ERROR, False),
    ("GET", RuntimeError("???"), ErrorKind.UNKNOWN, False),
]


@pytest.mark.parametrize("method,error,kind,retryable", EXC_CASES)
def test_exception_conformance(method, error, kind, retryable):
    ctx = _exc(method, error)
    assert ctx.kind() is kind
    assert ctx.is_retryable is retryable


def test_no_request_is_not_retryable():
    assert ErrorContext(ErrorKind.TIMEOUT, "t").is_retryable is False


def _body(body: object) -> ErrorContext:
    raw = body if isinstance(body, bytes) else json.dumps(body).encode()
    return error_context_from_response(_req("GET"), HttpResponse(status_code=400, headers={}, body=raw))


def test_ags_code_and_message_parsed():
    ctx = _body({"errorCode": 20006, "errorMessage": "bad token"})
    assert ctx.ags_code() == "20006"
    assert ctx.message() == "bad token"


def test_numeric_error_code_fallback():
    assert _body({"numericErrorCode": 10139, "errorMessage": "m"}).ags_code() == "10139"


def test_missing_fields_fallback():
    ctx = _body({"other": 1})
    assert ctx.ags_code() == ""
    assert ctx.message() == "HTTP 400"


def test_unparsable_error_body_fallback():
    ctx = _body(b"<html>oops</html>")
    assert ctx.kind() is ErrorKind.CLIENT_ERROR
    assert ctx.ags_code() == ""
    assert ctx.message() == "HTTP 400"
