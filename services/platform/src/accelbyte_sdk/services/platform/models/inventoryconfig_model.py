# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class InventoryConfig:
    """Inventory configuration for a store item, including slot usage and custom attribute schemas."""

    custom_attributes: dict[str, Any] | None = None
    """Custom additional attributes for this item. Definitions are managed at the namespace level."""
    server_custom_attributes: dict[str, Any] | None = None
    """Server-side custom additional attributes for this item. Definitions are managed at the namespace level."""
    slot_used: int | None = None
    """Number of inventory slots this item occupies."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "InventoryConfig":
        return cls(
            custom_attributes=d.get("customAttributes"),
            server_custom_attributes=d.get("serverCustomAttributes"),
            slot_used=d.get("slotUsed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.server_custom_attributes is not None:
            out["serverCustomAttributes"] = self.server_custom_attributes
        if self.slot_used is not None:
            out["slotUsed"] = self.slot_used
        return out
