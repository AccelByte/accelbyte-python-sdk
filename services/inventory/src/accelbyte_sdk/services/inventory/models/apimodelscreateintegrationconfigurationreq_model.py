# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsCreateIntegrationConfigurationReq:
    """Request body for creating an inventory integration configuration."""

    map_item_type: list[str] | None = None
    """List of item types that the integration configuration maps to the target inventory."""
    service_name: str
    """Name of the external service used by this integration configuration."""
    target_inventory_code: str
    """Inventory configuration code that receives items from this integration."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsCreateIntegrationConfigurationReq":
        return cls(
            map_item_type=d.get("mapItemType", []),
            service_name=d.get("serviceName"),
            target_inventory_code=d.get("targetInventoryCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.map_item_type is not None:
            out["mapItemType"] = self.map_item_type
        if self.service_name is not None:
            out["serviceName"] = self.service_name
        if self.target_inventory_code is not None:
            out["targetInventoryCode"] = self.target_inventory_code
        return out
