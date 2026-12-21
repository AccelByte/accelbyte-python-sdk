# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsXRayMatchPoolPodTickResult:
    pod_name: str
    tick_id: str
    timestamp: str
    total_match_backfilled: int
    total_match_created: int
    total_match_to_backfill: int
    total_ticket_backfilled: int
    total_ticket_for_backfill: int
    total_ticket_for_match: int
    total_ticket_in_queue: int
    total_ticket_matched: int

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsXRayMatchPoolPodTickResult":
        return cls(
            pod_name=d.get("podName"),
            tick_id=d.get("tickId"),
            timestamp=d.get("timestamp"),
            total_match_backfilled=d.get("totalMatchBackfilled"),
            total_match_created=d.get("totalMatchCreated"),
            total_match_to_backfill=d.get("totalMatchToBackfill"),
            total_ticket_backfilled=d.get("totalTicketBackfilled"),
            total_ticket_for_backfill=d.get("totalTicketForBackfill"),
            total_ticket_for_match=d.get("totalTicketForMatch"),
            total_ticket_in_queue=d.get("totalTicketInQueue"),
            total_ticket_matched=d.get("totalTicketMatched"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pod_name is not None:
            out["podName"] = self.pod_name
        if self.tick_id is not None:
            out["tickId"] = self.tick_id
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        if self.total_match_backfilled is not None:
            out["totalMatchBackfilled"] = self.total_match_backfilled
        if self.total_match_created is not None:
            out["totalMatchCreated"] = self.total_match_created
        if self.total_match_to_backfill is not None:
            out["totalMatchToBackfill"] = self.total_match_to_backfill
        if self.total_ticket_backfilled is not None:
            out["totalTicketBackfilled"] = self.total_ticket_backfilled
        if self.total_ticket_for_backfill is not None:
            out["totalTicketForBackfill"] = self.total_ticket_for_backfill
        if self.total_ticket_for_match is not None:
            out["totalTicketForMatch"] = self.total_ticket_for_match
        if self.total_ticket_in_queue is not None:
            out["totalTicketInQueue"] = self.total_ticket_in_queue
        if self.total_ticket_matched is not None:
            out["totalTicketMatched"] = self.total_ticket_matched
        return out
