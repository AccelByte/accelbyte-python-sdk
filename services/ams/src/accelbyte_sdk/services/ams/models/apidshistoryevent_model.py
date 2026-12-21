# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIDSHistoryEvent:
    """History event recorded for a dedicated server."""

    created_at: str
    exit_code: int
    """Process exit code recorded for the server event."""
    ip_address: str
    """IP address assigned to the dedicated server during the event."""
    reason: str
    """Reason associated with the server history event."""
    region: str
    """Region where the dedicated server was running for the event."""
    server_id: str
    """Unique identifier for the dedicated server."""
    session_id: str
    """Unique identifier for the session associated with the server event."""
    status: str
    """Status of the dedicated server during the event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIDSHistoryEvent":
        return cls(
            created_at=d.get("createdAt"),
            exit_code=d.get("exitCode"),
            ip_address=d.get("ipAddress"),
            reason=d.get("reason"),
            region=d.get("region"),
            server_id=d.get("serverId"),
            session_id=d.get("sessionId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.exit_code is not None:
            out["exitCode"] = self.exit_code
        if self.ip_address is not None:
            out["ipAddress"] = self.ip_address
        if self.reason is not None:
            out["reason"] = self.reason
        if self.region is not None:
            out["region"] = self.region
        if self.server_id is not None:
            out["serverId"] = self.server_id
        if self.session_id is not None:
            out["sessionId"] = self.session_id
        if self.status is not None:
            out["status"] = self.status
        return out
