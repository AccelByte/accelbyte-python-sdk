# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .oauthmodelticketendpointaction_model import OauthmodelTicketEndpointAction


@dataclass(kw_only=True)
class OauthmodelLoginQueueTicketResponse:
    """Login queue ticket with position information and polling intervals."""

    cancel: OauthmodelTicketEndpointAction
    estimated_waiting_time_in_seconds: int
    """Estimated waiting time in the queue, in seconds."""
    player_polling_time_in_seconds: int
    """Interval in seconds at which the client should poll for queue status updates."""
    position: int
    """Current position in the login queue."""
    reconnect_expired_at: int
    """Unix timestamp after which the reconnect window expires."""
    refresh: OauthmodelTicketEndpointAction
    ticket: str
    """Queue ticket identifier for the current login session."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelLoginQueueTicketResponse":
        return cls(
            cancel=OauthmodelTicketEndpointAction.from_dict(d["cancel"])
            if d.get("cancel")
            else None,
            estimated_waiting_time_in_seconds=d.get("estimatedWaitingTimeInSeconds"),
            player_polling_time_in_seconds=d.get("playerPollingTimeInSeconds"),
            position=d.get("position"),
            reconnect_expired_at=d.get("reconnectExpiredAt"),
            refresh=OauthmodelTicketEndpointAction.from_dict(d["refresh"])
            if d.get("refresh")
            else None,
            ticket=d.get("ticket"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cancel is not None:
            out["cancel"] = self.cancel.to_dict()
        if self.estimated_waiting_time_in_seconds is not None:
            out[
                "estimatedWaitingTimeInSeconds"
            ] = self.estimated_waiting_time_in_seconds
        if self.player_polling_time_in_seconds is not None:
            out["playerPollingTimeInSeconds"] = self.player_polling_time_in_seconds
        if self.position is not None:
            out["position"] = self.position
        if self.reconnect_expired_at is not None:
            out["reconnectExpiredAt"] = self.reconnect_expired_at
        if self.refresh is not None:
            out["refresh"] = self.refresh.to_dict()
        if self.ticket is not None:
            out["ticket"] = self.ticket
        return out
