# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRemoveUserRoleV4Request:
    """Request to remove a role from a user in specified namespaces."""

    assigned_namespaces: list[str]
    """Namespaces to remove the role from."""
    role_id: str
    """IAM role ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRemoveUserRoleV4Request":
        return cls(
            assigned_namespaces=d.get("assignedNamespaces", []),
            role_id=d.get("roleId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.role_id is not None:
            out["roleId"] = self.role_id
        return out
