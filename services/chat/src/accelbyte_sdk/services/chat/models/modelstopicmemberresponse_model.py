# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTopicMemberResponse:
    """Details of a single topic member."""

    is_admin: bool
    """Whether this member has admin privileges in the topic."""
    is_banned: bool
    """Whether this member is currently banned from the topic."""
    shard_id: str
    """Identifier of the shard assigned to this member."""
    user_id: str
    """AccelByte user ID of the topic member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTopicMemberResponse":
        return cls(
            is_admin=d.get("isAdmin"),
            is_banned=d.get("isBanned"),
            shard_id=d.get("shardId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_admin is not None:
            out["isAdmin"] = self.is_admin
        if self.is_banned is not None:
            out["isBanned"] = self.is_banned
        if self.shard_id is not None:
            out["shardId"] = self.shard_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
