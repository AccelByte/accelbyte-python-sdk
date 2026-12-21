# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUserResponse:
    """Session member details including status and platform information."""

    id_: str
    """AccelByte user ID of the session member."""
    platform_id: str
    """Platform identifier for the member's gaming platform."""
    platform_user_id: str
    """Platform-specific user ID for the member."""
    previous_status: str | None = None
    """The member's status before their last websocket disconnect. Valid values: INVITED,JOINED,CONNECTED,DISCONNECTED,DROPPED,REJECTED,KICKED,LEFT,TIMEOUT,TERMINATED,CANCELLED."""
    status: str
    """Member's session status (backward-compatible). Valid values: INVITED,JOINED,CONNECTED,DISCONNECTED,DROPPED,REJECTED,KICKED,LEFT,TIMEOUT,TERMINATED,CANCELLED."""
    status_v2: str
    """Member's current session status. Valid values: INVITED,JOINED,CONNECTED,DISCONNECTED,DROPPED,REJECTED,KICKED,LEFT,TIMEOUT,TERMINATED,CANCELLED."""
    updated_at: str
    """Timestamp when the member's status was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUserResponse":
        return cls(
            id_=d.get("id"),
            platform_id=d.get("platformID"),
            platform_user_id=d.get("platformUserID"),
            previous_status=d.get("previousStatus"),
            status=d.get("status"),
            status_v2=d.get("statusV2"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.platform_id is not None:
            out["platformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserID"] = self.platform_user_id
        if self.previous_status is not None:
            out["previousStatus"] = self.previous_status
        if self.status is not None:
            out["status"] = self.status
        if self.status_v2 is not None:
            out["statusV2"] = self.status_v2
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
