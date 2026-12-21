# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPublicUnbanTopicMembersRequest:
    """Request to unban one or more users from a topic."""

    user_i_ds: list[str]
    """List of user IDs to unban from the topic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPublicUnbanTopicMembersRequest":
        return cls(
            user_i_ds=d.get("userIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_i_ds is not None:
            out["userIDs"] = self.user_i_ds
        return out
