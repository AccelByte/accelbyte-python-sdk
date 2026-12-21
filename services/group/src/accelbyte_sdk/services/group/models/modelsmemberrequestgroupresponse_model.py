# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsMemberRequestGroupResponse:
    """Response returned after a user submits a join request or receives an invitation."""

    group_id: str
    """Unique identifier for the group."""
    user_id: str
    """Unique identifier for the requesting or invited user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMemberRequestGroupResponse":
        return cls(
            group_id=d.get("groupId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
