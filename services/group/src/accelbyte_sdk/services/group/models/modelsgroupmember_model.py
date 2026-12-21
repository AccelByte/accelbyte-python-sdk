# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGroupMember:
    """Basic group member information including the user's ID and assigned roles."""

    member_role_id: list[str]
    """List of role IDs assigned to this member."""
    user_id: str
    """Unique identifier for the group member."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGroupMember":
        return cls(
            member_role_id=d.get("memberRoleId", []),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.member_role_id is not None:
            out["memberRoleId"] = self.member_role_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
