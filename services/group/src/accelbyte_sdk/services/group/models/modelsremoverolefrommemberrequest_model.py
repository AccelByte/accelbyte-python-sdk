# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsRemoveRoleFromMemberRequest:
    """Request body for removing a member role from a user."""

    user_id: str
    """Unique identifier for the user to remove the role from."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRemoveRoleFromMemberRequest":
        return cls(
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
