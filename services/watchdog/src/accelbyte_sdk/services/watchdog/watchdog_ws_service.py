# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from typing import Any, Awaitable, Callable, Protocol, runtime_checkable

from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.ws.ws_service_base import WsCodec, WsServiceBase
from accelbyte_sdk.core.ws.keyed_json import KeyedJsonCodec
from .watchdog_ws_message_types import WatchdogMsgTypes
from .watchdog_ws_models import (
    ReadyRequest,
    HeartbeatRequest,
    ClaimRequest,
    ResetSessionTimeoutRequest,
    DrainNotif,
)


# ── Interface Protocol ────────────────────────────────────────────────────────


@runtime_checkable
class IWatchdogWsService(Protocol):
    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        ...

    async def disconnect(self) -> None:
        ...

    def with_ds_id(self, value: str) -> "IWatchdogWsService":
        ...

    def with_url(self, url: str) -> "IWatchdogWsService":
        ...

    # Request methods
    async def ready(self, dsid: str) -> Result[None]:
        ...

    async def heartbeat(self) -> Result[None]:
        ...

    async def claim(self, session_id: str) -> Result[None]:
        ...

    async def reset_session_timeout(
        self, new_timeout: int | None = None
    ) -> Result[None]:
        ...

    # Notification subscriptions
    def on_drain_notif(self, handler: Callable[[DrainNotif], Awaitable[None]]) -> None:
        ...

    def off_drain_notif(self, handler: Callable[[DrainNotif], Awaitable[None]]) -> None:
        ...


# ── Concrete service ──────────────────────────────────────────────────────────


class WatchdogWsService(WsServiceBase):
    """Watchdog WebSocket service (keyed-json)."""

    _SERVICE_NAME = "watchdog"
    _WS_PATH = "/watchdog"
    _SESSION_HEADER = "ams-dsid"
    _SEND_AUTH = False
    _SESSION_ID_KEYS = {}

    def _new_codec(self) -> WsCodec:
        return KeyedJsonCodec()

    def with_ds_id(self, value: str) -> "WatchdogWsService":
        """Set the value sent in the ``ams-dsid`` header on connect."""
        self._session_id = value
        return self

    def with_url(self, url: str) -> "WatchdogWsService":
        """Connect to ``url`` as given instead of ``<base_url>/watchdog``."""
        self._url_override = url
        return self

    # ── Request methods ───────────────────────────────────────────────────────

    async def ready(self, dsid: str) -> Result[None]:
        _payload = ReadyRequest(dsid=dsid).to_dict()
        return await self._send(WatchdogMsgTypes.READY_REQUEST, _payload)

    async def heartbeat(self) -> Result[None]:
        _payload = HeartbeatRequest().to_dict()
        return await self._send(WatchdogMsgTypes.HEARTBEAT_REQUEST, _payload)

    async def claim(self, session_id: str) -> Result[None]:
        _payload = ClaimRequest(session_id=session_id).to_dict()
        return await self._send(WatchdogMsgTypes.CLAIM_REQUEST, _payload)

    async def reset_session_timeout(
        self, new_timeout: int | None = None
    ) -> Result[None]:
        _payload = ResetSessionTimeoutRequest(new_timeout=new_timeout).to_dict()
        return await self._send(
            WatchdogMsgTypes.RESET_SESSION_TIMEOUT_REQUEST, _payload
        )

    # ── Notification subscriptions ────────────────────────────────────────────

    def on_drain_notif(self, handler: Callable[[DrainNotif], Awaitable[None]]) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(DrainNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("drain", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(WatchdogMsgTypes.DRAIN_NOTIF, _existing)
        self._notif_wrappers.setdefault("drain", {})[id(handler)] = _wrap
        self.subscribe(WatchdogMsgTypes.DRAIN_NOTIF, _wrap)

    def off_drain_notif(self, handler: Callable[[DrainNotif], Awaitable[None]]) -> None:
        _wrap = self._notif_wrappers.get("drain", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(WatchdogMsgTypes.DRAIN_NOTIF, _wrap)
