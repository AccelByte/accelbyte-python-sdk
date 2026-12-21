# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPermissionDeleteRequest:
    """Request to remove a specific permission from a role."""

    action: int
    """Bitmask of actions to remove (1=Create, 2=Read, 4=Update, 8=Delete)."""
    resource: str
    """Permission resource string identifying the protected resource."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPermissionDeleteRequest":
        return cls(
            action=d.get("Action"),
            resource=d.get("Resource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["Action"] = self.action
        if self.resource is not None:
            out["Resource"] = self.resource
        return out
