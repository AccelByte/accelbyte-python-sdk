# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonclientpermissionset_model import AccountcommonClientPermissionSet


@dataclass(kw_only=True)
class ClientmodelListClientPermissionSet:
    """List of client permission sets."""

    client_permissions: list[AccountcommonClientPermissionSet]
    """List of permission set entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelListClientPermissionSet":
        return cls(
            client_permissions=[
                AccountcommonClientPermissionSet.from_dict(x)
                for x in d.get("clientPermissions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_permissions is not None:
            out["clientPermissions"] = [x.to_dict() for x in self.client_permissions]
        return out
