# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsTicketObservabilityHistory:
    action: str
    expired_at: str
    id_: str
    payload: dict[str, Any]
    pod_name: str
    tick_id: int
    timestamp: str
    party_id: str
    ticket_id: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsTicketObservabilityHistory":
        return cls(
            action=d.get("Action"),
            expired_at=d.get("ExpiredAt"),
            id_=d.get("ID"),
            payload=d.get("Payload"),
            pod_name=d.get("PodName"),
            tick_id=d.get("TickID"),
            timestamp=d.get("Timestamp"),
            party_id=d.get("party_id"),
            ticket_id=d.get("ticket_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["Action"] = self.action
        if self.expired_at is not None:
            out["ExpiredAt"] = self.expired_at
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.payload is not None:
            out["Payload"] = self.payload
        if self.pod_name is not None:
            out["PodName"] = self.pod_name
        if self.tick_id is not None:
            out["TickID"] = self.tick_id
        if self.timestamp is not None:
            out["Timestamp"] = self.timestamp
        if self.party_id is not None:
            out["party_id"] = self.party_id
        if self.ticket_id is not None:
            out["ticket_id"] = self.ticket_id
        return out
