# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonGroupAndRoleMappingForPatch:
    """Role and group mapping for a partial role update."""

    assign_namespaces: list[str] | None = None
    """Role assign namespaces, if empty, then the role must a global and will assign with * as namespace"""
    group: str
    """Gmail account group, for now, we only accept email as the group name"""
    role_id: str | None = None
    """Role that will assign to if match this group"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonGroupAndRoleMappingForPatch":
        return cls(
            assign_namespaces=d.get("assignNamespaces", []),
            group=d.get("group"),
            role_id=d.get("roleId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assign_namespaces is not None:
            out["assignNamespaces"] = self.assign_namespaces
        if self.group is not None:
            out["group"] = self.group
        if self.role_id is not None:
            out["roleId"] = self.role_id
        return out
