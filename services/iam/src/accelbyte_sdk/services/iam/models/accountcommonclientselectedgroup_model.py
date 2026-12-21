# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonClientSelectedGroup:
    """Selected permission group with chosen actions."""

    group_id: str
    """Unique identifier for the permission group."""
    selected_actions: list[int]
    """Action bitmasks selected for this group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonClientSelectedGroup":
        return cls(
            group_id=d.get("groupId"),
            selected_actions=d.get("selectedActions", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.selected_actions is not None:
            out["selectedActions"] = self.selected_actions
        return out
