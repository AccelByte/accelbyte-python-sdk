# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Permission:
    """IAM permission granting access to a resource with a specific action bitmask."""

    action: int | None = None
    """Bitmask encoding the allowed actions (1=Create, 2=Read, 4=Update, 8=Delete)."""
    resource: str | None = None
    """Resource string identifying the protected resource."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Permission":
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
