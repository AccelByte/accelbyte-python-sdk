# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsIntegrationConfigurationResp:
    """Response body that describes an inventory integration configuration."""

    created_at: str
    """Timestamp when this integration configuration was created."""
    id_: str
    """Unique identifier for the integration configuration."""
    item_types: list[str]
    """Item types mapped by this integration configuration."""
    namespace: str
    """Namespace that owns the integration configuration."""
    service_name: str
    """Name of the external service used by the integration configuration."""
    status: str
    """Current status of the integration configuration."""
    target_inventory_code: str
    """Inventory configuration code that receives items from this integration."""
    updated_at: str
    """Timestamp when the integration configuration was last updated."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsIntegrationConfigurationResp":
        return cls(
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            item_types=d.get("itemTypes", []),
            namespace=d.get("namespace"),
            service_name=d.get("serviceName"),
            status=d.get("status"),
            target_inventory_code=d.get("targetInventoryCode"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_types is not None:
            out["itemTypes"] = self.item_types
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.service_name is not None:
            out["serviceName"] = self.service_name
        if self.status is not None:
            out["status"] = self.status
        if self.target_inventory_code is not None:
            out["targetInventoryCode"] = self.target_inventory_code
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
