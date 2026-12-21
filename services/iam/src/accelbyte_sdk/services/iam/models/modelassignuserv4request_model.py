# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelAssignUserV4Request:
    """Request to assign a user to a role."""

    assigned_namespaces: list[str]
    """Namespaces in which this role assignment is active."""
    namespace: str
    """User's namespace"""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAssignUserV4Request":
        return cls(
            assigned_namespaces=d.get("assignedNamespaces", []),
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
