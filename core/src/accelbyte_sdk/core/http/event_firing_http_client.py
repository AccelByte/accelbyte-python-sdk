# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import time
from collections.abc import Callable, Mapping
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.log_field import LogField

# Request header that suppresses the SDK's request/response logging for that request (Core
# Requirements: log squelch). SDK-internal: stripped before sending. "false" or "0" keeps logging on.
LOG_SQUELCH_HEADER = "X-AB-LogSquelch"

PreSendHook = Callable[[HttpRequest], "HttpRequest | None"]
PostSendHook = Callable[[HttpRequest, Result[HttpResponse]], "Result[HttpResponse] | None"]


def _take_log_squelch(request: HttpRequest) -> tuple[HttpRequest, bool]:
    """Returns (request without the squelch header, whether logging is suppressed)."""
    key = next((k for k in request.headers if k.lower() == LOG_SQUELCH_HEADER.lower()), None)
    if key is None:
        return request, False
    headers = {k: v for k, v in request.headers.items() if k != key}
    squelched = str(request.headers[key]).strip().lower() not in ("false", "0")
    return HttpRequest(
        method=request.method, url=request.url, headers=headers, body=request.body,
        retry_non_idempotent=request.retry_non_idempotent,
    ), squelched


def _content_type(headers: Mapping[str, object]) -> str | None:
    """Content-Type from request (str) or response (list of str) headers, name case-insensitive."""
    for k, v in headers.items():
        if k.lower() == "content-type":
            return ", ".join(v) if isinstance(v, list) else str(v)
    return None


class EventFiringHttpClient(HttpClient):
    def __init__(
        self,
        inner: HttpClient,
        debugger: Debugger,
        log_bodies: bool = False,
        redactor: LogRedactor | None = None,
    ) -> None:
        self._inner = inner
        self._debugger = debugger
        self._log_bodies = log_bodies
        self._redactor = redactor or LogRedactor()
        self._pre_send_hooks: list[PreSendHook] = []
        self._post_send_hooks: list[PostSendHook] = []

    def add_pre_send_hook(self, hook: PreSendHook) -> None:
        """Runs on every attempt just before the request is sent (headers and token already applied).

        The hook may mutate the request in place or return a replacement. A hook that raises is skipped."""
        self._pre_send_hooks.append(hook)

    def add_post_send_hook(self, hook: PostSendHook) -> None:
        """Runs on every attempt right after the result arrives. It may return a replacement result.
        A hook that raises is skipped."""
        self._post_send_hooks.append(hook)

    def _warn_hook_skipped(self, exc: Exception) -> None:
        try:
            self._debugger.warn(f"[HTTP] hook raised and was skipped: {type(exc).__name__}")
        except Exception:
            pass  # logging must never break the request

    async def send(self, request: HttpRequest) -> Result[HttpResponse]:
        request, squelched = _take_log_squelch(request)
        for hook in list(self._pre_send_hooks):
            try:
                replaced = hook(request)
            except Exception as exc:
                self._warn_hook_skipped(exc)
                continue
            if replaced is not None:
                request = replaced
        result = await self._send_logged(request, squelched)
        for hook in list(self._post_send_hooks):
            try:
                replaced = hook(request, result)
            except Exception as exc:
                self._warn_hook_skipped(exc)
                continue
            if replaced is not None:
                result = replaced
        return result

    async def _send_logged(self, request: HttpRequest, squelched: bool) -> Result[HttpResponse]:
        # Gate before building any log string (Swappable-Interfaces section 4).
        level = getattr(self._debugger, "level", None)
        tracing = (level is None or level() <= LogLevel.TRACE) and not squelched
        red = self._redactor
        if tracing:
            fields = [LogField(key=k, value=v) for k, v in red.request_headers(request.headers)]
            if self._log_bodies and request.body:
                body = red.body(request.body, url=request.url, content_type=_content_type(request.headers))
                fields.append(LogField(key="body", value=body))
            self._debugger.trace(f"[HTTP REQ] {request.method} {red.url(request.url)}", *fields)
        start = time.monotonic()
        result = await self._inner.send(request)
        elapsed_ms = (time.monotonic() - start) * 1000

        if result.is_ok():
            if tracing:
                res = result.ok
                fields = []
                if self._log_bodies:
                    body = red.body(res.body, url=request.url, content_type=_content_type(res.headers))
                    fields = [
                        LogField(key="headers", value=red.response_headers(res.headers)),
                        LogField(key="body", value=body),
                    ]
                self._debugger.trace(f"[HTTP RES] {res.status_code} ({elapsed_ms:.1f}ms)", *fields)
        elif not squelched:
            message = red.message(result.err.message(), url=request.url)
            self._debugger.error(f"[HTTP ERR] {message} ({elapsed_ms:.1f}ms)")
        return result

    async def aclose(self) -> None:
        await self._inner.aclose()
