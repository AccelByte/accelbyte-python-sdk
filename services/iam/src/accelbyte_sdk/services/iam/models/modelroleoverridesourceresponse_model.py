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
class ModelRoleOverrideSourceResponse:
    """Original permissions before any role overrides."""

    permissions: list[AccountcommonOverrideRolePermission]
    """Base role permissions."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRoleOverrideSourceResponse":
        return cls(
            permissions=[
                AccountcommonOverrideRolePermission.from_dict(x)
                for x in d.get("permissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        return out
