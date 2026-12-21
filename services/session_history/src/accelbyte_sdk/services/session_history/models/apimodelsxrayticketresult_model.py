# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsXRayTicketResult:
    elapsed_time: float
    id_: str
    is_backfill: bool | None = None
    is_pivot: bool | None = None
    matchpool: str
    member_attributes: dict[str, Any] | None = None
    pod_name: str
    reason: str
    region: str
    tick_id: str
    ticket_id: str
    ticket_status: str
    timestamp: str
    total_players: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayTicketResult":
        return cls(
            elapsed_time=d.get("elapsedTime"),
            id_=d.get("id"),
            is_backfill=d.get("isBackfill"),
            is_pivot=d.get("isPivot"),
            matchpool=d.get("matchpool"),
            member_attributes=d.get("memberAttributes"),
            pod_name=d.get("podName"),
            reason=d.get("reason"),
            region=d.get("region"),
            tick_id=d.get("tickId"),
            ticket_id=d.get("ticketId"),
            ticket_status=d.get("ticketStatus"),
            timestamp=d.get("timestamp"),
            total_players=d.get("totalPlayers"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.elapsed_time is not None:
            out["elapsedTime"] = self.elapsed_time
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_backfill is not None:
            out["isBackfill"] = self.is_backfill
        if self.is_pivot is not None:
            out["isPivot"] = self.is_pivot
        if self.matchpool is not None:
            out["matchpool"] = self.matchpool
        if self.member_attributes is not None:
            out["memberAttributes"] = self.member_attributes
        if self.pod_name is not None:
            out["podName"] = self.pod_name
        if self.reason is not None:
            out["reason"] = self.reason
        if self.region is not None:
            out["region"] = self.region
        if self.tick_id is not None:
            out["tickId"] = self.tick_id
        if self.ticket_id is not None:
            out["ticketId"] = self.ticket_id
        if self.ticket_status is not None:
            out["ticketStatus"] = self.ticket_status
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.total_players is not None:
            out["totalPlayers"] = self.total_players
        return out
