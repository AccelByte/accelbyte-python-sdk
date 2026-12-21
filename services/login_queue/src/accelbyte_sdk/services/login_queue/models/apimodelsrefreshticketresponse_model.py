# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelslink_model import ApimodelsLink


@dataclass(kw_only=True)
class ApimodelsRefreshTicketResponse:
    """Current position and timing details for a refreshed login queue ticket."""

    cancel: ApimodelsLink
    estimated_waiting_time_in_seconds: int
    """Estimated number of seconds remaining before the player can log in."""
    namespace: str
    """Namespace the refreshed ticket belongs to."""
    player_polling_time_in_seconds: int
    """Interval in seconds that the client should wait before polling again."""
    position: int
    """Current position of the player in the login queue."""
    reconnect_expired_at: int
    """Unix timestamp after which the ticket no longer allows reconnection."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsRefreshTicketResponse":
        return cls(
            cancel=ApimodelsLink.from_dict(d["cancel"]) if d.get("cancel") else None,
            estimated_waiting_time_in_seconds=d.get("estimatedWaitingTimeInSeconds"),
            namespace=d.get("namespace"),
            player_polling_time_in_seconds=d.get("playerPollingTimeInSeconds"),
            position=d.get("position"),
            reconnect_expired_at=d.get("reconnectExpiredAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cancel is not None:
            out["cancel"] = self.cancel.to_dict()
        if self.estimated_waiting_time_in_seconds is not None:
            out[
                "estimatedWaitingTimeInSeconds"
            ] = self.estimated_waiting_time_in_seconds
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.player_polling_time_in_seconds is not None:
            out["playerPollingTimeInSeconds"] = self.player_polling_time_in_seconds
        if self.position is not None:
            out["position"] = self.position
        if self.reconnect_expired_at is not None:
            out["reconnectExpiredAt"] = self.reconnect_expired_at
        return out
