# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
from accelbyte_sdk.core.types import AccelByteError, ErrorContext, ErrorKind, Result


def make_err(msg: str = "boom") -> ErrorContext:
    return ErrorContext(kind=ErrorKind.UNKNOWN, message=msg)


def test_result_success():
    r = Result.success(42)
    assert r.is_ok()
    assert not r.is_err()
    assert r.ok == 42
    assert r.err is None


def test_result_failure():
    r = Result.failure(make_err())
    assert r.is_err()
    assert not r.is_ok()
    assert r.ok is None
    assert r.err is not None


def test_unwrap_success():
    r = Result.success("hello")
    assert r.unwrap() == "hello"


def test_unwrap_failure_raises():
    r = Result.failure(make_err("auth failed"))
    with pytest.raises(AccelByteError) as exc_info:
        r.unwrap()
    assert "auth failed" in str(exc_info.value)


def test_unwrap_or():
    r = Result.failure(make_err())
    assert r.unwrap_or("default") == "default"

    r2 = Result.success("real")
    assert r2.unwrap_or("default") == "real"


def test_error_context_fields():
    ctx = ErrorContext(
        kind=ErrorKind.TIMEOUT,
        message="request timed out",
        ags_code="20001",
    )
    assert ctx.kind() == ErrorKind.TIMEOUT
    assert ctx.message() == "request timed out"
    assert ctx.ags_code() == "20001"
    assert ctx.request() is None
    assert ctx.response() is None
    assert ctx.duration() is None
    assert ctx.cause() is None
