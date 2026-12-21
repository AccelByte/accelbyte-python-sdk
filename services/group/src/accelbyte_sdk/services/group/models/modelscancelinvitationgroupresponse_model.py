# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCancelInvitationGroupResponse:
    """Response returned after successfully cancelling a group invitation."""

    group_id: str
    """Unique identifier for the group whose invitation the operation cancelled."""
    user_id: str
    """Unique identifier for the user whose invitation the operation cancelled."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCancelInvitationGroupResponse":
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
