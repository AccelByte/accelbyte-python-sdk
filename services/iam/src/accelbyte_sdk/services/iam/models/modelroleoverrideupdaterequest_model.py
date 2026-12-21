# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonoverriderolepermission_model import (
    AccountcommonOverrideRolePermission,
)
from .accountcommonreplacerolepermission_model import AccountcommonReplaceRolePermission


@dataclass(kw_only=True)
class ModelRoleOverrideUpdateRequest:
    """Request to update role permission overrides."""

    additions: list[AccountcommonOverrideRolePermission]
    """Permissions to add on top of the base role."""
    exclusions: list[AccountcommonOverrideRolePermission]
    """Permissions to remove from the base role."""
    overrides: list[AccountcommonOverrideRolePermission]
    """Permissions that replace specific base role permissions."""
    replacements: list[AccountcommonReplaceRolePermission]
    """Permissions that fully replace base role permissions."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleOverrideUpdateRequest":
        return cls(
            additions=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("additions") or []
            ],
            exclusions=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("exclusions") or []
            ],
            overrides=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("overrides") or []
            ],
            replacements=[
                AccountcommonReplaceRolePermission.from_dict(x)
                for x in d.get("replacements") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additions is not None:
            out["additions"] = [x.to_dict() for x in self.additions]
        if self.exclusions is not None:
            out["exclusions"] = [x.to_dict() for x in self.exclusions]
        if self.overrides is not None:
            out["overrides"] = [x.to_dict() for x in self.overrides]
        if self.replacements is not None:
            out["replacements"] = [x.to_dict() for x in self.replacements]
        return out
