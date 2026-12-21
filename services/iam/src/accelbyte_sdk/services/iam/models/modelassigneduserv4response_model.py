# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelAssignedUserV4Response:
    """Role assignment details for an assigned user."""

    assigned_namespaces: list[str]
    """Namespaces in which the role assignment is active."""
    display_name: str
    """Display name of the user."""
    email: str
    """Email address of the user."""
    role_id: str
    """IAM role ID."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAssignedUserV4Response":
        return cls(
            assigned_namespaces=d.get("assignedNamespaces", []),
            display_name=d.get("displayName"),
            email=d.get("email"),
            role_id=d.get("roleId"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.assigned_namespaces is not None:
            out["assignedNamespaces"] = self.assigned_namespaces
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email is not None:
            out["email"] = self.email
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
