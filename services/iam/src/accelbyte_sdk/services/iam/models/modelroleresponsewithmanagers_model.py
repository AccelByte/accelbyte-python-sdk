# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonrolemanager_model import AccountcommonRoleManager
from .accountcommonpermission_model import AccountcommonPermission


@dataclass(kw_only=True)
class ModelRoleResponseWithManagers:
    """Role details including permissions and the list of managers."""

    admin_role: bool
    """Whether this role grants admin privileges."""
    is_wildcard: bool
    """Whether this is a wildcard role that grants access to all resources."""
    managers: list[AccountcommonRoleManager]
    """Users who manage this role."""
    permissions: list[AccountcommonPermission]
    """Permissions granted by this role."""
    role_id: str
    """IAM role ID."""
    role_name: str
    """Display name of the role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleResponseWithManagers":
        return cls(
            admin_role=d.get("adminRole"),
            is_wildcard=d.get("isWildcard"),
            managers=[
                AccountcommonRoleManager.from_dict(x) for x in d.get("managers") or []
            ],
            permissions=[
                AccountcommonPermission.from_dict(x) for x in d.get("permissions") or []
            ],
            role_id=d.get("roleId"),
            role_name=d.get("roleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.admin_role is not None:
            out["adminRole"] = self.admin_role
        if self.is_wildcard is not None:
            out["isWildcard"] = self.is_wildcard
        if self.managers is not None:
            out["managers"] = [x.to_dict() for x in self.managers]
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        if self.role_id is not None:
            out["roleId"] = self.role_id
        if self.role_name is not None:
            out["roleName"] = self.role_name
        return out
