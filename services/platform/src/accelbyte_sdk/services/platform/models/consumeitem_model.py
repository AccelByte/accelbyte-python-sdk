# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ConsumeItem:
    """Item identifier for consuming an inventory item using a third-party ID or AccelByte item identity."""

    ext_item_def_id: str | None = None
    """Third party item sku or def"""
    ext_item_id: str | None = None
    """Third party item/entitlement id"""
    item_identity: str | None = None
    """AB item identity"""
    item_identity_type: str | None = None
    """AB item identity type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConsumeItem":
        return cls(
            ext_item_def_id=d.get("extItemDefId"),
            ext_item_id=d.get("extItemId"),
            item_identity=d.get("itemIdentity"),
            item_identity_type=d.get("itemIdentityType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ext_item_def_id is not None:
            out["extItemDefId"] = self.ext_item_def_id
        if self.ext_item_id is not None:
            out["extItemId"] = self.ext_item_id
        if self.item_identity is not None:
            out["itemIdentity"] = self.item_identity
        if self.item_identity_type is not None:
            out["itemIdentityType"] = self.item_identity_type
        return out
