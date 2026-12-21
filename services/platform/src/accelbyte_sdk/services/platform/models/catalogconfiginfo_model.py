# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CatalogConfigInfo:
    """Catalog configuration settings for a namespace."""

    enable_inventory_check: bool
    """Whether inventory checks run for item purchases."""
    item_deletion_check_config: list[str] | None = None
    """Configuration defining which checks must pass before a user can delete an item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CatalogConfigInfo":
        return cls(
            enable_inventory_check=d.get("enableInventoryCheck"),
            item_deletion_check_config=d.get("itemDeletionCheckConfig", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_inventory_check is not None:
            out["enableInventoryCheck"] = self.enable_inventory_check
        if self.item_deletion_check_config is not None:
            out["itemDeletionCheckConfig"] = self.item_deletion_check_config
        return out
