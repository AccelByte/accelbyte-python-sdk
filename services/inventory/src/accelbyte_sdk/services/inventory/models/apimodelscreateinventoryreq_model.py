# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsCreateInventoryReq:
    """Request body for creating an inventory for a user."""

    inventory_configuration_code: str
    """Inventory configuration code used to create the inventory."""
    user_id: str
    """Unique identifier for the user who will own the new inventory."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsCreateInventoryReq":
        return cls(
            inventory_configuration_code=d.get("inventoryConfigurationCode"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.inventory_configuration_code is not None:
            out["inventoryConfigurationCode"] = self.inventory_configuration_code
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
