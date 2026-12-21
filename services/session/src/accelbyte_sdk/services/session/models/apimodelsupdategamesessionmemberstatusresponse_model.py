# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateGameSessionMemberStatusResponse:
    """Response after updating a member's status in a game session."""

    status: str
    """Member's session status (backward-compatible). Valid values: INVITED,JOINED,CONNECTED,DISCONNECTED,DROPPED,REJECTED,KICKED,LEFT,TIMEOUT,TERMINATED,CANCELLED."""
    status_v2: str
    """Member's current session status. Valid values: INVITED,JOINED,CONNECTED,DISCONNECTED,DROPPED,REJECTED,KICKED,LEFT,TIMEOUT,TERMINATED,CANCELLED."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsUpdateGameSessionMemberStatusResponse":
        return cls(
            status=d.get("status"),
            status_v2=d.get("statusV2"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status is not None:
            out["status"] = self.status
        if self.status_v2 is not None:
            out["statusV2"] = self.status_v2
        return out
