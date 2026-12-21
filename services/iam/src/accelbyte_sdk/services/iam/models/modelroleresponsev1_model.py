# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonpermissionv1_model import AccountcommonPermissionV1


@dataclass(kw_only=True)
class ModelRoleResponseV1:
    """Role details including permissions and configuration flags."""

    is_wildcard: bool
    """Whether this is a wildcard role that grants access to all resources."""
    permissions: list[AccountcommonPermissionV1]
    """Permissions granted by this role."""
    role_id: str
    """IAM role ID."""
    role_name: str
    """Display name of the role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleResponseV1":
        return cls(
            is_wildcard=d.get("IsWildcard"),
            permissions=[
                AccountcommonPermissionV1.from_dict(x)
                for x in d.get("Permissions") or []
            ],
            role_id=d.get("RoleId"),
            role_name=d.get("RoleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_wildcard is not None:
            out["IsWildcard"] = self.is_wildcard
        if self.permissions is not None:
            out["Permissions"] = [x.to_dict() for x in self.permissions]
        if self.role_id is not None:
            out["RoleId"] = self.role_id
        if self.role_name is not None:
            out["RoleName"] = self.role_name
        return out
