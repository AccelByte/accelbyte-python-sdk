# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsrolepermission_model import ModelsRolePermission


@dataclass(kw_only=True)
class ModelsUpdateMemberRolePermissionsRequest:
    """Request body for updating the permissions of a member role."""

    member_role_permissions: list[ModelsRolePermission]
    """Updated list of permissions for the member role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateMemberRolePermissionsRequest":
        return cls(
            member_role_permissions=[
                ModelsRolePermission.from_dict(x)
                for x in d.get("memberRolePermissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.member_role_permissions is not None:
            out["memberRolePermissions"] = [
                x.to_dict() for x in self.member_role_permissions
            ]
        return out
