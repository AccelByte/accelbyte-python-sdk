# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonclientselectedgroup_model import AccountcommonClientSelectedGroup


@dataclass(kw_only=True)
class AccountcommonClientModulePermission:
    """Permission settings for a client module, including the resource and action scope."""

    module_id: str
    """Unique identifier for the module."""
    selected_groups: list[AccountcommonClientSelectedGroup]
    """Permission groups selected for this module."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonClientModulePermission":
        return cls(
            module_id=d.get("moduleId"),
            selected_groups=[
                AccountcommonClientSelectedGroup.from_dict(x)
                for x in d.get("selectedGroups") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.module_id is not None:
            out["moduleId"] = self.module_id
        if self.selected_groups is not None:
            out["selectedGroups"] = [x.to_dict() for x in self.selected_groups]
        return out
