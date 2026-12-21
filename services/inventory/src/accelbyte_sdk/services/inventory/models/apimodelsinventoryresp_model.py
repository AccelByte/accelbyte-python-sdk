# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsInventoryResp:
    """Response body that describes a user's inventory."""

    created_at: str
    """Timestamp when the inventory was created."""
    id_: str
    """Unique identifier for the inventory."""
    inventory_configuration_code: str
    """Inventory configuration code used to create the inventory."""
    inventory_configuration_id: str
    """Unique identifier for the inventory configuration associated with the inventory."""
    max_slots: int
    """Maximum number of slots currently available in the inventory."""
    max_upgrade_slots: int
    """Maximum number of additional slots that the inventory can gain through upgrades."""
    namespace: str
    """Namespace that owns the inventory."""
    updated_at: str
    """Timestamp when the inventory was last updated."""
    used_count_slots: int
    """Number of inventory slots currently occupied."""
    user_id: str
    """Unique identifier for the user who owns the inventory."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsInventoryResp":
        return cls(
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            inventory_configuration_code=d.get("inventoryConfigurationCode"),
            inventory_configuration_id=d.get("inventoryConfigurationId"),
            max_slots=d.get("maxSlots"),
            max_upgrade_slots=d.get("maxUpgradeSlots"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
            used_count_slots=d.get("usedCountSlots"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.inventory_configuration_code is not None:
            out["inventoryConfigurationCode"] = self.inventory_configuration_code
        if self.inventory_configuration_id is not None:
            out["inventoryConfigurationId"] = self.inventory_configuration_id
        if self.max_slots is not None:
            out["maxSlots"] = self.max_slots
        if self.max_upgrade_slots is not None:
            out["maxUpgradeSlots"] = self.max_upgrade_slots
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.used_count_slots is not None:
            out["usedCountSlots"] = self.used_count_slots
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
