# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserRolesV4Response:
    """IAM role assignment for a user, including the role name and the namespaces it applies to."""

    assigned_namespaces: list[str]
    """Namespaces where the role applies."""
    role_id: str
    """IAM role ID."""
    role_name: str
    """Human-readable name of the role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserRolesV4Response":
        return cls(
            assigned_namespaces=d.get("assignedNamespaces", []),
            role_id=d.get("roleId"),
            role_name=d.get("roleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.role_name is not None:
            out["roleName"] = self.role_name
        return out
