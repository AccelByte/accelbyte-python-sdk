# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserRequestFriendRequest:
    """Request to send a friend request to another user."""

    friend_id: str | None = None
    """AccelByte user ID of the user to send a friend request to."""
    friend_public_id: str | None = None
    """Public ID of the user to send a friend request to. Used as an alternative to friendId."""
    metadata: dict[str, str] | None = None
    """Optional key-value metadata attached to the friend request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserRequestFriendRequest":
        return cls(
            friend_id=d.get("friendId"),
            friend_public_id=d.get("friendPublicId"),
            metadata=d.get("metadata"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.friend_id is not None:
            out["friendId"] = self.friend_id
        if self.friend_public_id is not None:
            out["friendPublicId"] = self.friend_public_id
        if self.metadata is not None:
            out["metadata"] = self.metadata
        return out
