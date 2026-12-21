# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from dataclasses import dataclass
from datetime import timedelta
from accelbyte_sdk.core.types.enums import ErrorKind


@dataclass
class RequestInfo:
    method: str
    url: str


@dataclass
class ResponseInfo:
    status_code: int


class ErrorContext:
    def __init__(
        self,
        kind: ErrorKind,
        message: str,
        *,
        request: RequestInfo | None = None,
        response: ResponseInfo | None = None,
        duration: timedelta | None = None,
        ags_code: str | None = None,
        cause: Exception | None = None,
    ) -> None:
        self._kind = kind
        self._message = message
        self._request = request
        self._response = response
        self._duration = duration
        self._ags_code = ags_code or ""
        self._cause = cause

    def request(self) -> RequestInfo | None:
        return self._request

    def response(self) -> ResponseInfo | None:
        return self._response

    def duration(self) -> timedelta | None:
        return self._duration

    def kind(self) -> ErrorKind:
        return self._kind

    def ags_code(self) -> str:
        return self._ags_code

    def message(self) -> str:
        return self._message

    def cause(self) -> Exception | None:
        return self._cause

    @property
    def is_retryable(self) -> bool:
        """True only when the default retry policy would retry this failure.

        GET, HEAD or OPTIONS, and a timeout, a network failure, or HTTP 500/502/503/504.
        Ignores the per-request retry_non_idempotent opt-in.
        """
        if self._request is None or self._request.method.upper() not in ("GET", "HEAD", "OPTIONS"):
            return False
        if self._kind in (ErrorKind.TIMEOUT, ErrorKind.NETWORK_UNREACHABLE):
            return True
        return self._response is not None and self._response.status_code in (500, 502, 503, 504)

    def __str__(self) -> str:
        return f"[{self._kind.value}] {self._message}"
