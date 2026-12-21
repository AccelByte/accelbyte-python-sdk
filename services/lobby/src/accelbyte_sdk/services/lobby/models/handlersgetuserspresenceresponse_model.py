# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .handlersuserpresence_model import HandlersUserPresence


@dataclass(kw_only=True)
class HandlersGetUsersPresenceResponse:
    """Aggregated presence counts by availability status and individual presence records for a set of queried users."""

    away: int
    """Number of users with away availability status."""
    busy: int
    """Number of users with busy availability status."""
    data: list[HandlersUserPresence]
    """Individual presence records for each queried user."""
    invisible: int
    """Number of users with invisible availability status."""
    offline: int
    """Number of users with offline availability status."""
    online: int
    """Number of users with online availability status."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "HandlersGetUsersPresenceResponse":
        return cls(
            away=d.get("away"),
            busy=d.get("busy"),
            data=[HandlersUserPresence.from_dict(x) for x in d.get("data") or []],
            invisible=d.get("invisible"),
            offline=d.get("offline"),
            online=d.get("online"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.away is not None:
            out["away"] = self.away
        if self.busy is not None:
            out["busy"] = self.busy
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.invisible is not None:
            out["invisible"] = self.invisible
        if self.offline is not None:
            out["offline"] = self.offline
        if self.online is not None:
            out["online"] = self.online
        return out
