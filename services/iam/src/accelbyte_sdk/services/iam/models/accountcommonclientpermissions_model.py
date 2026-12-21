# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonclientpermission_model import AccountcommonClientPermission


@dataclass(kw_only=True)
class AccountcommonClientPermissions:
    """Collection of client permissions."""

    permissions: list[AccountcommonClientPermission]
    """List of permission entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonClientPermissions":
        return cls(
            permissions=[
                AccountcommonClientPermission.from_dict(x)
                for x in d.get("permissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        return out
