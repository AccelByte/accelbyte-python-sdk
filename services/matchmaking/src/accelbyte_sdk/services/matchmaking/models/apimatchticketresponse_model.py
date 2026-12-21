# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIMatchTicketResponse:
    """Response returned after successfully creating a matchmaking ticket."""

    match_ticket_id: str
    """Unique identifier of the created matchmaking ticket."""
    queue_time: int
    """Estimated time in seconds the ticket may spend in the queue."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchTicketResponse":
        return cls(
            match_ticket_id=d.get("matchTicketID"),
            queue_time=d.get("queueTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.match_ticket_id is not None:
            out["matchTicketID"] = self.match_ticket_id
        if self.queue_time is not None:
            out["queueTime"] = self.queue_time
        return out
