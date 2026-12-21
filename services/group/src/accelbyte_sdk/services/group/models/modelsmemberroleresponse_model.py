# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsrolepermission_model import ModelsRolePermission


@dataclass(kw_only=True)
class ModelsMemberRoleResponse:
    """Member role details including its name and permissions."""

    member_role_id: str
    """Unique identifier for the member role."""
    member_role_name: str
    """Display name of the member role."""
    member_role_permissions: list[ModelsRolePermission]
    """List of permissions granted to members assigned this role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMemberRoleResponse":
        return cls(
            member_role_id=d.get("memberRoleId"),
            member_role_name=d.get("memberRoleName"),
            member_role_permissions=[
                ModelsRolePermission.from_dict(x)
                for x in d.get("memberRolePermissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.member_role_id is not None:
            out["memberRoleId"] = self.member_role_id
        if self.member_role_name is not None:
            out["memberRoleName"] = self.member_role_name
        if self.member_role_permissions is not None:
            out["memberRolePermissions"] = [
                x.to_dict() for x in self.member_role_permissions
            ]
        return out
