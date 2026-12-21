# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRoleUpdateRequest:
    """Request to update a role name and configuration flags."""

    deletable: bool | None = None
    """Whether the role is deletable."""
    is_wildcard: bool
    """Whether this is a wildcard role that grants access to all resources."""
    role_name: str
    """Display name for the role."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleUpdateRequest":
        return cls(
            deletable=d.get("deletable"),
            is_wildcard=d.get("isWildcard"),
            role_name=d.get("roleName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deletable is not None:
            out["deletable"] = self.deletable
        if self.is_wildcard is not None:
            out["isWildcard"] = self.is_wildcard
        if self.role_name is not None:
            out["roleName"] = self.role_name
        return out
