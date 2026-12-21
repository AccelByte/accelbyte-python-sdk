# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonoverriderolepermission_model import (
    AccountcommonOverrideRolePermission,
)


@dataclass(kw_only=True)
class AccountcommonReplaceRolePermission:
    """Replacement permission set for a role."""

    replacement: AccountcommonOverrideRolePermission
    target: str
    """List of permissions that replace the role's current permission set."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonReplaceRolePermission":
        return cls(
            replacement=AccountcommonOverrideRolePermission.from_dict(d["replacement"])
            if d.get("replacement")
            else None,
            target=d.get("target"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.replacement is not None:
            out["replacement"] = self.replacement.to_dict()
        if self.target is not None:
            out["target"] = self.target
        return out
