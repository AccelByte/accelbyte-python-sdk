# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsKickGroupMemberResponse:
    """Response after removing a member from the group."""

    group_id: str
    """Unique identifier for the group."""
    kicked_user_id: str
    """Unique identifier for the user removed from the group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsKickGroupMemberResponse":
        return cls(
            group_id=d.get("groupId"),
            kicked_user_id=d.get("kickedUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.kicked_user_id is not None:
            out["kickedUserId"] = self.kicked_user_id
        return out
