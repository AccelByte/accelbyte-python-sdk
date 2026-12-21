# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class IamPermission:
    """IAM permission definition specifying a resource and the permitted action."""

    action: int
    """Bitmask value representing the permitted action on the resource."""
    resource: str
    """Resource identifier the permission applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IamPermission":
        return cls(
            action=d.get("action"),
            resource=d.get("resource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.resource is not None:
            out["resource"] = self.resource
        return out
