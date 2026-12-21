# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetUserGroupInformationResponse:
    """Group membership details for a specific user, including their roles and join timestamp."""

    group_id: str
    """Unique identifier for the group."""
    joined_at: str
    """Timestamp when the user joined the group. Format: ISO 8601 (RFC 3339)."""
    member_role_id: list[str]
    """List of role IDs assigned to the user within this group."""
    status: str | None = None
    """Current membership status of the user in the group."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetUserGroupInformationResponse":
        return cls(
            group_id=d.get("groupId"),
            joined_at=d.get("joinedAt"),
            member_role_id=d.get("memberRoleId", []),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.joined_at is not None:
            out["joinedAt"] = self.joined_at
        if self.member_role_id is not None:
            out["memberRoleId"] = self.member_role_id
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
