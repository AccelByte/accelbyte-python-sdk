# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsSessionInviteRequest:
    """Request to invite a player to a session."""

    metadata: dict[str, str] | None = None
    """Optional metadata to attach to the invitation."""
    platform_id: str
    """Platform identifier of the invited player's gaming platform."""
    user_id: str
    """AccelByte user ID of the player to invite."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsSessionInviteRequest":
        return cls(
            metadata=d.get("metadata"),
            platform_id=d.get("platformID"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.platform_id is not None:
            out["platformID"] = self.platform_id
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
