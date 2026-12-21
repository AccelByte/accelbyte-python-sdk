# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonallowedpermission_model import AccountcommonAllowedPermission


@dataclass(kw_only=True)
class AccountcommonPermissionGroup:
    """Permission group with selectable actions."""

    group: str
    """Group display name."""
    group_id: str
    """Unique identifier for the permission group."""
    permissions: list[AccountcommonAllowedPermission]
    """List of permissions in this group."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonPermissionGroup":
        return cls(
            group=d.get("group"),
            group_id=d.get("groupId"),
            permissions=[
                AccountcommonAllowedPermission.from_dict(x)
                for x in d.get("permissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group is not None:
            out["group"] = self.group
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        return out
