# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonOverrideRolePermission:
    """Permission override for a role, replacing the default resource access."""

    actions: list[int]
    """List of action bitmasks that override the default permissions."""
    resource: str
    """Resource path the override applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonOverrideRolePermission":
        return cls(
            actions=d.get("actions", []),
            resource=d.get("resource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actions is not None:
            out["actions"] = self.actions
        if self.resource is not None:
            out["resource"] = self.resource
        return out
