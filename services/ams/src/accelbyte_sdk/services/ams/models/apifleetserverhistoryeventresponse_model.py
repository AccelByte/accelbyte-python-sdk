# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetServerHistoryEventResponse:
    """State transition event for a fleet server."""

    created_at: str
    exit_code: int
    """Exit code reported for the server event."""
    fleet_id: str
    """Unique identifier for the fleet associated with the event."""
    new_state: str
    """Server state after the event occurred."""
    old_state: str
    """Server state before the event occurred."""
    reason: str
    """Reason associated with the server state change."""
    server_id: str
    """Unique identifier for the server associated with the event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetServerHistoryEventResponse":
        return cls(
            created_at=d.get("createdAt"),
            exit_code=d.get("exitCode"),
            fleet_id=d.get("fleetId"),
            new_state=d.get("newState"),
            old_state=d.get("oldState"),
            reason=d.get("reason"),
            server_id=d.get("serverId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.exit_code is not None:
            out["exitCode"] = self.exit_code
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        if self.new_state is not None:
            out["newState"] = self.new_state
        if self.old_state is not None:
            out["oldState"] = self.old_state
        if self.reason is not None:
            out["reason"] = self.reason
        if self.server_id is not None:
            out["serverId"] = self.server_id
        return out
