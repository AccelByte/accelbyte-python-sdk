# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class HandlersUserPresence:
    """Presence record for a single user, including current availability, activity, platform, and last seen time."""

    activity: str
    """User-defined activity string, such as the current in-game activity or status text."""
    availability: str
    """Availability status of the user, such as online, offline, away, busy, or invisible."""
    last_seen_at: str
    """Timestamp when the user was last seen online. Format: ISO 8601."""
    namespace: str
    """Namespace the user belongs to."""
    platform: str
    """Platform the user is currently active on, such as steam, psn, or xbox."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "HandlersUserPresence":
        return cls(
            activity=d.get("activity"),
            availability=d.get("availability"),
            last_seen_at=d.get("lastSeenAt"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.activity is not None:
            out["activity"] = self.activity
        if self.availability is not None:
            out["availability"] = self.availability
        if self.last_seen_at is not None:
            out["lastSeenAt"] = self.last_seen_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
