# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUnbanTopicMemberResult:
    """Result of a topic member unban operation."""

    user_ids: list[str]
    """List of user IDs that were successfully unbanned."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUnbanTopicMemberResult":
        return cls(
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
