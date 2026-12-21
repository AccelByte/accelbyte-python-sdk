# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Generic machinery shared by every generated ``<Svc>WsService``.

A generated service subclasses :class:`WsServiceBase` and only sets class
attributes (URL path, session header, codec, ...) plus one typed method per
request and one ``on_``/``off_`` pair per notification. Everything that talks
to the socket lives here:

- connect / disconnect (URL from the spec's ``x-ws-url``, ``Authorization``,
  the session header from ``x-session-header``, format-specific headers,
  an optional URL override, ``_url_override``, set by the generated
  ``with_url`` of ``x-with-url`` specs);
- request/response correlation with a timeout, returned as ``Result``;
- fire-and-forget sends for formats without correlation;
- notification subscribe / unsubscribe, keyed by the wire message type.

The wire format itself is a :class:`WsCodec` (one module per format).
"""

from __future__ import annotations
import asyncio
import inspect
from typing import TYPE_CHECKING, Any, Callable, ClassVar
from urllib.parse import urlsplit

from accelbyte_sdk.core.config.service_urls import apply_service_url
from accelbyte_sdk.core.config.url_security import insecure_scheme_error, is_plain_scheme, url_scheme
from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.interfaces.websocket_connection import WebSocketConnection
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.ws.codec import WsCodec, WsFrame
from accelbyte_sdk.core.ws.default_websocket_connection import (
    DefaultWebSocketConnection,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


# Settings-Spec section 4 rule 6: https -> wss, wss kept. No plain scheme is ever built (loopback included).
_WS_SCHEME_FOR: dict[str, str] = {"https": "wss", "wss": "wss"}


def _to_ws_scheme(url: str) -> str:
    """Map a base or override URL to its WebSocket URL. A plain http or ws scheme is a ConfigError."""
    if is_plain_scheme(url):
        raise insecure_scheme_error()
    scheme = url_scheme(url)
    if scheme not in _WS_SCHEME_FOR:
        raise ValueError(f"base_url has unrecognized scheme: {url!r}")
    return urlsplit(url)._replace(scheme=_WS_SCHEME_FOR[scheme]).geturl()


def to_ws_url(base_url: str, path: str) -> str:
    return _to_ws_scheme(base_url.rstrip("/")) + path


class WsServiceBase:
    """Base class of every generated WebSocket service."""

    # ── Set by the generated subclass ────────────────────────────────────────
    #: Service name, used in listener ids and error messages.
    _SERVICE_NAME: ClassVar[str] = "ws"
    #: Path appended to the base URL (spec ``x-ws-url``).
    _WS_PATH: ClassVar[str] = "/"
    #: Header that carries the session id on connect (spec ``x-session-header``).
    _SESSION_HEADER: ClassVar[str | None] = None
    #: Send ``Authorization: Bearer <token>`` on connect.
    _SEND_AUTH: ClassVar[bool] = True
    #: Extra headers every connect sends (e.g. the JSON-RPC envelope markers).
    _CONNECT_HEADERS: ClassVar[dict[str, str]] = {}
    #: Inbound message type -> payload keys that carry a server-assigned session id.
    _SESSION_ID_KEYS: ClassVar[dict[str, tuple[str, ...]]] = {}
    #: Message type synthesised locally when the connection closes, if any.
    _DISCONNECTED_TYPE: ClassVar[str | None] = None

    _REQUEST_TIMEOUT_S: float = 30.0

    def __init__(
        self, sdk: AccelByteSDK, connection: WebSocketConnection | None = None
    ) -> None:
        self._sdk = sdk
        self._conn: WebSocketConnection = connection or DefaultWebSocketConnection(
            debugger=sdk.debugger, options=sdk.config.options().ws,
            redactor=LogRedactor(sdk.config.options().logging.redact_keys),
            log_bodies=sdk.config.options().logging.http_body,
        )
        self._codec: WsCodec = self._new_codec()
        self._pending: dict[str, asyncio.Future] = {}
        self._listeners: dict[str, list[Callable]] = {}
        self._handler_tasks: set[asyncio.Future] = set()
        self._notif_wrappers: dict[str, dict[int, Callable]] = {}
        self._id_counter = 0
        self._session_id: str | None = None
        self._url_override: str | None = None

    # ── Subclass hook ────────────────────────────────────────────────────────

    def _new_codec(self) -> WsCodec:
        raise NotImplementedError("generated WS services override _new_codec()")

    # ── Public surface ───────────────────────────────────────────────────────

    @property
    def connection(self) -> WebSocketConnection:
        return self._conn

    @property
    def session_id(self) -> str | None:
        """Session id sent in the session header on (re)connect, if any."""
        return self._session_id

    def _listener_id(self) -> str:
        return f"{self._SERVICE_NAME}::dispatch"

    def _build_url(self) -> str:
        if self._url_override:
            return self._url_override
        # service_urls (Settings-Spec resolution rule): an override is a BASE replacing
        # <base_url>/<service>; https becomes wss, wss is kept, plain schemes are a ConfigError.
        config = self._sdk.config
        full = config.base_url().rstrip("/") + self._WS_PATH
        return _to_ws_scheme(apply_service_url(config, full))

    async def connect_headers(self, extra_headers: dict[str, str] | None = None) -> dict[str, str]:
        """Headers for a connect: fresh bearer token, session header, format markers.

        Also what a reconnect layer calls before each attempt so the token and the
        captured session id are current.
        """
        headers: dict[str, str] = {}
        if self._SEND_AUTH:
            token_result = await self._sdk.credentials.get_valid_token()
            headers["Authorization"] = f"Bearer {token_result.unwrap()}"
        if self._session_id and self._SESSION_HEADER:
            headers[self._SESSION_HEADER] = self._session_id
        headers.update(self._CONNECT_HEADERS)
        if extra_headers:
            headers.update(extra_headers)
        return headers

    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        headers = await self.connect_headers(extra_headers)
        url = self._build_url()

        self._codec.reset()
        lid = self._listener_id()
        self._conn.add_message_listener(lid, self._dispatch)
        self._conn.add_close_listener(lid, self._on_close)
        await self._conn.connect(url, headers)

    async def disconnect(self) -> None:
        lid = self._listener_id()
        self._conn.remove_message_listener(lid)
        self._conn.remove_close_listener(lid)
        self._fail_pending(f"{self._SERVICE_NAME} connection closed")
        await self._conn.close()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_) -> None:
        await self.disconnect()

    def subscribe(self, msg_type: str, handler: Callable) -> None:
        self._listeners.setdefault(msg_type, []).append(handler)

    def unsubscribe(self, msg_type: str, handler: Callable) -> None:
        handlers = self._listeners.get(msg_type)
        if handlers and handler in handlers:
            handlers.remove(handler)

    # ── Sending ──────────────────────────────────────────────────────────────

    def _next_id(self) -> str:
        self._id_counter += 1
        return str(self._id_counter)

    async def _send_request(self, msg_type: str, payload: Any) -> Result[Any]:
        """Send a request and wait for the response with the same id.

        Resolves with the response frame's payload. A JSON-RPC ``error`` is
        returned as a ``SERVER_ERROR`` failure.
        """
        if not self._codec.supports_correlation:
            raise TypeError(
                f"{self._SERVICE_NAME}: wire format has no request/response correlation"
            )
        msg_id = self._next_id()
        fut: asyncio.Future[WsFrame] = asyncio.get_running_loop().create_future()
        self._pending[msg_id] = fut
        try:
            await self._conn.send(self._codec.encode(msg_type, msg_id, payload))
            frame = await asyncio.wait_for(fut, timeout=self._REQUEST_TIMEOUT_S)
        except asyncio.TimeoutError:
            return Result.failure(
                ErrorContext(
                    ErrorKind.TIMEOUT,
                    f"{self._SERVICE_NAME} request '{msg_type}' timed out after {self._REQUEST_TIMEOUT_S}s",
                )
            )
        except Exception as exc:
            return Result.failure(
                ErrorContext(ErrorKind.NETWORK_UNREACHABLE, str(exc), cause=exc)
            )
        finally:
            self._pending.pop(msg_id, None)
        if frame.error is not None:
            return Result.failure(self._rpc_error(msg_type, frame.error))
        return Result.success(frame.payload)

    async def _send(self, msg_type: str, payload: Any) -> Result[None]:
        """Send a message that gets no correlated response."""
        try:
            await self._conn.send(self._codec.encode(msg_type, None, payload))
        except Exception as exc:
            return Result.failure(
                ErrorContext(ErrorKind.NETWORK_UNREACHABLE, str(exc), cause=exc)
            )
        return Result.success(None)

    def _rpc_error(self, msg_type: str, error: Any) -> ErrorContext:
        if isinstance(error, dict):
            code = error.get("code")
            message = error.get("message", "")
            return ErrorContext(
                ErrorKind.SERVER_ERROR,
                f"{self._SERVICE_NAME} '{msg_type}' error {code}: {message}",
                ags_code=None if code is None else str(code),
            )
        return ErrorContext(
            ErrorKind.SERVER_ERROR, f"{self._SERVICE_NAME} '{msg_type}' error: {error}"
        )

    # ── Receiving ────────────────────────────────────────────────────────────

    def _fail_pending(self, reason: str) -> None:
        for fut in list(self._pending.values()):
            if not fut.done():
                fut.set_exception(ConnectionError(reason))
        self._pending.clear()

    def _on_close(self, code: int, reason: str) -> None:
        self._fail_pending(
            f"{self._SERVICE_NAME} connection closed (code={code}, reason={reason!r})"
        )
        if self._DISCONNECTED_TYPE:
            self._notify(
                WsFrame(
                    type=self._DISCONNECTED_TYPE,
                    payload={"code": code, "message": reason},
                )
            )

    def _dispatch(self, raw: str) -> None:
        for frame in self._codec.decode(raw):
            self._handle_frame(frame)

    def _handle_frame(self, frame: WsFrame) -> None:
        keys = self._SESSION_ID_KEYS.get(frame.type)
        if keys and isinstance(frame.payload, dict):
            for key in keys:
                session_id = frame.payload.get(key)
                if session_id:
                    self._session_id = session_id
                    break

        if frame.id is not None and frame.id in self._pending:
            fut = self._pending.pop(frame.id)
            if not fut.done():
                fut.set_result(frame)
            return

        self._notify(frame)

    def _notify(self, frame: WsFrame) -> None:
        for handler in list(self._listeners.get(frame.type, [])):
            try:
                result = handler(frame.payload)
                if not inspect.isawaitable(result):
                    continue  # sync handler: already ran
                task = asyncio.ensure_future(result)
            except Exception as exc:
                self._sdk.debugger.error(
                    f"Unhandled exception in {self._SERVICE_NAME} notification handler: {exc!r}"
                )
                continue
            self._handler_tasks.add(task)  # hold a reference so the task is not garbage collected
            task.add_done_callback(self._handler_tasks.discard)
            task.add_done_callback(self._log_task_exception)

    def _log_task_exception(self, task: asyncio.Task) -> None:
        exc = task.exception() if not task.cancelled() else None
        if exc is not None:
            self._sdk.debugger.error(
                f"Unhandled exception in {self._SERVICE_NAME} notification handler: {exc!r}"
            )


__all__ = ["WsCodec", "WsFrame", "WsServiceBase", "to_ws_url"]
