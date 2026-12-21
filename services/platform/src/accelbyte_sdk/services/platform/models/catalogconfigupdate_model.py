# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CatalogConfigUpdate:
    """Request body for updating catalog configuration settings."""

    enable_inventory_check: bool
    """Whether to enable inventory checks for item purchases."""
    item_deletion_check_config: list[str] | None = None
    """Updated configuration for checks required before item deletion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CatalogConfigUpdate":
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
