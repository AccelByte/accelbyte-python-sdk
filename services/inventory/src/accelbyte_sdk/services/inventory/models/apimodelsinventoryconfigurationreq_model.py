# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsInventoryConfigurationReq:
    """Request body for updating an inventory configuration."""

    code: str
    """Unique code that identifies the inventory configuration."""
    description: str | None = None
    """Human-readable description of the inventory configuration."""
    initial_max_slots: int
    """Maximum number of slots available when an inventory of this configuration is first created."""
    max_instances_per_user: int
    """Maximum number of inventories of this configuration that a single user can own."""
    max_upgrade_slots: int
    """Maximum number of additional slots that inventories of this configuration can gain through upgrades."""
    name: str | None = None
    """Human-readable name of the inventory configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsInventoryConfigurationReq":
        return cls(
            code=d.get("code"),
            description=d.get("description"),
            initial_max_slots=d.get("initialMaxSlots"),
            max_instances_per_user=d.get("maxInstancesPerUser"),
            max_upgrade_slots=d.get("maxUpgradeSlots"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.description is not None:
            out["description"] = self.description
        if self.initial_max_slots is not None:
            out["initialMaxSlots"] = self.initial_max_slots
        if self.max_instances_per_user is not None:
            out["maxInstancesPerUser"] = self.max_instances_per_user
        if self.max_upgrade_slots is not None:
            out["maxUpgradeSlots"] = self.max_upgrade_slots
        if self.name is not None:
            out["name"] = self.name
        return out
