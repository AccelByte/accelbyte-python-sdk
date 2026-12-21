# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsRolePermission:
    """Permission entry for a member role, specifying a resource and the allowed actions."""

    action: int
    """Bitmask integer representing the allowed actions on the resource."""
    resource_name: str
    """Name of the resource this permission applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRolePermission":
        return cls(
            action=d.get("action"),
            resource_name=d.get("resourceName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.resource_name is not None:
            out["resourceName"] = self.resource_name
        return out
