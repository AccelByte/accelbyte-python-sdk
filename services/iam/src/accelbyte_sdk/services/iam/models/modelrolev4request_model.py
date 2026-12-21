# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRoleV4Request:
    """Request to create or update a role."""

    admin_role: bool
    """Whether this role grants admin privileges. Defaults to false when not specified."""
    deletable: bool | None = None
    """Whether the role is deletable."""
    is_wildcard: bool
    """Whether this is a wildcard role that grants access to all resources. Defaults to false when not specified."""
    role_name: str
    """Display name for the role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleV4Request":
        return cls(
            admin_role=d.get("adminRole"),
            deletable=d.get("deletable"),
            is_wildcard=d.get("isWildcard"),
            role_name=d.get("roleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.admin_role is not None:
            out["adminRole"] = self.admin_role
        if self.deletable is not None:
            out["deletable"] = self.deletable
        if self.is_wildcard is not None:
            out["isWildcard"] = self.is_wildcard
        if self.role_name is not None:
            out["roleName"] = self.role_name
        return out
