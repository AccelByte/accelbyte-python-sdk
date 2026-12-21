# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonAllowedPermission:
    """Permission entry defining the resource and allowed actions."""

    allowed_actions: list[int]
    """List of allowed action bitmasks for the resource."""
    resource: str
    """Resource path this permission applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonAllowedPermission":
        return cls(
            allowed_actions=d.get("allowedActions", []),
            resource=d.get("resource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_actions is not None:
            out["allowedActions"] = self.allowed_actions
        if self.resource is not None:
            out["resource"] = self.resource
        return out
