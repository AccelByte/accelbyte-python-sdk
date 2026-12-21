# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""The one place an HTTP response or transport failure becomes an ErrorContext.

Generated service code and HTTP clients call these; they never map kinds themselves.
"""

from __future__ import annotations

import asyncio
import json
import socket
from datetime import timedelta
from typing import Any

import httpx

from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, RequestInfo, ResponseInfo
from accelbyte_sdk.core.types.http_response import HttpResponse


def kind_for_status(status: int) -> ErrorKind:
    if status in (401, 403):
        return ErrorKind.AUTH_ERROR
    if status == 429:
        return ErrorKind.RATE_LIMITED
    if status >= 500:
        return ErrorKind.SERVER_ERROR
    return ErrorKind.CLIENT_ERROR


def _body_fields(body: bytes | None, status: int) -> tuple[str, str]:
    """(ags_code, message) from an AGS error body; ("", "HTTP <status>") when absent."""
    ags_code = ""
    message = ""
    try:
        data: Any = json.loads(body) if body else None
        if isinstance(data, dict):
            code = data.get("errorCode")
            if code is None or code == "":
                code = data.get("numericErrorCode")
            if code is not None:
                ags_code = str(code)
            msg = data.get("errorMessage")
            if isinstance(msg, str):
                message = msg
    except Exception:
        pass
    return ags_code, message or f"HTTP {status}"


def error_context_from_response(
    request: RequestInfo | None,
    response: HttpResponse,
    duration: timedelta | None = None,
) -> ErrorContext:
    status = response.status_code
    ags_code, message = _body_fields(response.body, status)
    return ErrorContext(
        kind=kind_for_status(status),
        message=message,
        request=request,
        response=ResponseInfo(status_code=status),
        duration=duration,
        ags_code=ags_code,
    )


def kind_for_exception(error: BaseException) -> ErrorKind:
    if isinstance(error, asyncio.CancelledError):
        return ErrorKind.CANCELLED
    if isinstance(error, (httpx.TimeoutException, TimeoutError)):
        return ErrorKind.TIMEOUT
    if isinstance(error, (httpx.InvalidURL, httpx.UnsupportedProtocol)):
        return ErrorKind.CONFIG_ERROR
    if isinstance(error, (httpx.TransportError, ConnectionError, socket.gaierror)):
        return ErrorKind.NETWORK_UNREACHABLE
    if isinstance(error, (ValueError, UnicodeError)):  # includes json.JSONDecodeError
        return ErrorKind.PARSE_ERROR
    return ErrorKind.UNKNOWN


def error_context_from_exception(
    request: RequestInfo | None,
    error: BaseException,
    duration: timedelta | None = None,
) -> ErrorContext:
    cause = error if isinstance(error, Exception) else None
    return ErrorContext(
        kind=kind_for_exception(error),
        message=str(error) or type(error).__name__,
        request=request,
        duration=duration,
        ags_code="",
        cause=cause,
    )
