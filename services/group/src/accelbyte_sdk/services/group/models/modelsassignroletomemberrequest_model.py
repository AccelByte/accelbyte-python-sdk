# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsAssignRoleToMemberRequest:
    """Request body for assigning a member role, containing the target user's ID."""

    user_id: str
    """Unique identifier for the user to assign the role to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAssignRoleToMemberRequest":
        return cls(
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
