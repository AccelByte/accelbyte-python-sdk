# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from typing import Any, Awaitable, Callable, Protocol, runtime_checkable

from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.ws.ws_service_base import WsCodec, WsServiceBase
from accelbyte_sdk.core.ws.json_envelope import JsonEnvelopeCodec
from .dshub_ws_message_types import DshubMsgTypes
from .dshub_ws_models import (
    ConnectedNotif,
    DisconnectedNotif,
    ServerClaimedNotif,
    BackfillProposalNotif,
    SessionMemberChangedNotif,
    SessionEndedNotif,
    SessionServerSecretNotif,
    BackfillTicketExpireNotif,
)


# ── Interface Protocol ────────────────────────────────────────────────────────


@runtime_checkable
class IDshubWsService(Protocol):
    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        ...

    async def disconnect(self) -> None:
        ...

    def with_server_id(self, value: str) -> "IDshubWsService":
        ...

    # Request methods

    # Notification subscriptions
    def on_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_server_claimed_notif(
        self, handler: Callable[[ServerClaimedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_server_claimed_notif(
        self, handler: Callable[[ServerClaimedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_backfill_proposal_notif(
        self, handler: Callable[[BackfillProposalNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_backfill_proposal_notif(
        self, handler: Callable[[BackfillProposalNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_session_member_changed_notif(
        self, handler: Callable[[SessionMemberChangedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_session_member_changed_notif(
        self, handler: Callable[[SessionMemberChangedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_session_ended_notif(
        self, handler: Callable[[SessionEndedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_session_ended_notif(
        self, handler: Callable[[SessionEndedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_session_server_secret_notif(
        self, handler: Callable[[SessionServerSecretNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_session_server_secret_notif(
        self, handler: Callable[[SessionServerSecretNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_backfill_ticket_expire_notif(
        self, handler: Callable[[BackfillTicketExpireNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_backfill_ticket_expire_notif(
        self, handler: Callable[[BackfillTicketExpireNotif], Awaitable[None]]
    ) -> None:
        ...


# ── Concrete service ──────────────────────────────────────────────────────────


class DshubWsService(WsServiceBase):
    """Dshub WebSocket service (json-envelope)."""

    _SERVICE_NAME = "dshub"
    _WS_PATH = "/dshub"
    _SESSION_HEADER = "X-Ab-ServerID"
    _SEND_AUTH = True
    _SESSION_ID_KEYS = {}
    _DISCONNECTED_TYPE = DshubMsgTypes.DISCONNECTED_NOTIF

    def _new_codec(self) -> WsCodec:
        return JsonEnvelopeCodec()

    def with_server_id(self, value: str) -> "DshubWsService":
        """Set the value sent in the ``X-Ab-ServerID`` header on connect."""
        self._session_id = value
        return self

    # ── Request methods ───────────────────────────────────────────────────────

    # ── Notification subscriptions ────────────────────────────────────────────

    def on_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(ConnectedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("DSHUB_CONNECTED", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.CONNECTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("DSHUB_CONNECTED", {})[id(handler)] = _wrap
        self.subscribe(DshubMsgTypes.CONNECTED_NOTIF, _wrap)

    def off_connected_notif(
        self, handler: Callable[[ConnectedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("DSHUB_CONNECTED", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(DshubMsgTypes.CONNECTED_NOTIF, _wrap)

    def on_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(DisconnectedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("DSHUB_DISCONNECTED", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.DISCONNECTED_NOTIF, _existing)
        self._notif_wrappers.setdefault("DSHUB_DISCONNECTED", {})[id(handler)] = _wrap
        self.subscribe(DshubMsgTypes.DISCONNECTED_NOTIF, _wrap)

    def off_disconnected_notif(
        self, handler: Callable[[DisconnectedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("DSHUB_DISCONNECTED", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(DshubMsgTypes.DISCONNECTED_NOTIF, _wrap)

    def on_server_claimed_notif(
        self, handler: Callable[[ServerClaimedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(ServerClaimedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("serverClaimed", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(DshubMsgTypes.SERVER_CLAIMED_NOTIF, _existing)
        self._notif_wrappers.setdefault("serverClaimed", {})[id(handler)] = _wrap
        self.subscribe(DshubMsgTypes.SERVER_CLAIMED_NOTIF, _wrap)

    def off_server_claimed_notif(
        self, handler: Callable[[ServerClaimedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("serverClaimed", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(DshubMsgTypes.SERVER_CLAIMED_NOTIF, _wrap)

    def on_backfill_proposal_notif(
        self, handler: Callable[[BackfillProposalNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(BackfillProposalNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("BACKFILL_PROPOSAL", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.BACKFILL_PROPOSAL_NOTIF, _existing)
        self._notif_wrappers.setdefault("BACKFILL_PROPOSAL", {})[id(handler)] = _wrap
        self.subscribe(DshubMsgTypes.BACKFILL_PROPOSAL_NOTIF, _wrap)

    def off_backfill_proposal_notif(
        self, handler: Callable[[BackfillProposalNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("BACKFILL_PROPOSAL", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(DshubMsgTypes.BACKFILL_PROPOSAL_NOTIF, _wrap)

    def on_session_member_changed_notif(
        self, handler: Callable[[SessionMemberChangedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(SessionMemberChangedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("SESSION_MEMBER_CHANGED", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.SESSION_MEMBER_CHANGED_NOTIF, _existing)
        self._notif_wrappers.setdefault("SESSION_MEMBER_CHANGED", {})[
            id(handler)
        ] = _wrap
        self.subscribe(DshubMsgTypes.SESSION_MEMBER_CHANGED_NOTIF, _wrap)

    def off_session_member_changed_notif(
        self, handler: Callable[[SessionMemberChangedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("SESSION_MEMBER_CHANGED", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(DshubMsgTypes.SESSION_MEMBER_CHANGED_NOTIF, _wrap)

    def on_session_ended_notif(
        self, handler: Callable[[SessionEndedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(SessionEndedNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("SESSION_ENDED_NOTIF", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.SESSION_ENDED_NOTIF, _existing)
        self._notif_wrappers.setdefault("SESSION_ENDED_NOTIF", {})[id(handler)] = _wrap
        self.subscribe(DshubMsgTypes.SESSION_ENDED_NOTIF, _wrap)

    def off_session_ended_notif(
        self, handler: Callable[[SessionEndedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("SESSION_ENDED_NOTIF", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(DshubMsgTypes.SESSION_ENDED_NOTIF, _wrap)

    def on_session_server_secret_notif(
        self, handler: Callable[[SessionServerSecretNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(SessionServerSecretNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("SESSION_SERVER_SECRET", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.SESSION_SERVER_SECRET_NOTIF, _existing)
        self._notif_wrappers.setdefault("SESSION_SERVER_SECRET", {})[
            id(handler)
        ] = _wrap
        self.subscribe(DshubMsgTypes.SESSION_SERVER_SECRET_NOTIF, _wrap)

    def off_session_server_secret_notif(
        self, handler: Callable[[SessionServerSecretNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("SESSION_SERVER_SECRET", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(DshubMsgTypes.SESSION_SERVER_SECRET_NOTIF, _wrap)

    def on_backfill_ticket_expire_notif(
        self, handler: Callable[[BackfillTicketExpireNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(payload: Any) -> None:
            await handler(BackfillTicketExpireNotif.from_dict(payload))

        _existing = self._notif_wrappers.get("BACKFILL_TICKET_EXPIRE", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(DshubMsgTypes.BACKFILL_TICKET_EXPIRE_NOTIF, _existing)
        self._notif_wrappers.setdefault("BACKFILL_TICKET_EXPIRE", {})[
            id(handler)
        ] = _wrap
        self.subscribe(DshubMsgTypes.BACKFILL_TICKET_EXPIRE_NOTIF, _wrap)

    def off_backfill_ticket_expire_notif(
        self, handler: Callable[[BackfillTicketExpireNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("BACKFILL_TICKET_EXPIRE", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(DshubMsgTypes.BACKFILL_TICKET_EXPIRE_NOTIF, _wrap)
