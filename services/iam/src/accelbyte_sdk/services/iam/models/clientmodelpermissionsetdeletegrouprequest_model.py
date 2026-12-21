# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ClientmodelPermissionSetDeleteGroupRequest:
    """Request to delete a permission group from a module."""

    group_id: str | None = None
    """Unique identifier for the permission group to delete."""
    module_id: str
    """Unique identifier for the module containing the group."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ClientmodelPermissionSetDeleteGroupRequest":
        return cls(
            group_id=d.get("groupId"),
            module_id=d.get("moduleId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.group_id is not None:
            out["groupId"] = self.group_id
        if self.module_id is not None:
            out["moduleId"] = self.module_id
        return out
