# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelIncomingFriendsWithTimeData:
    """Incoming friend request record with the requester's user ID and request timestamp."""

    friend_id: str
    """AccelByte user ID of the user who sent the friend request."""
    requested_at: str
    """Timestamp when the sender submitted the friend request. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelIncomingFriendsWithTimeData":
        return cls(
            friend_id=d.get("friendId"),
            requested_at=d.get("requestedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_id is not None:
            out["friendId"] = self.friend_id
        if self.requested_at is not None:
            out["requestedAt"] = self.requested_at
        return out
