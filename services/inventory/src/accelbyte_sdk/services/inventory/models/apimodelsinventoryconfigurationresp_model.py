# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsInventoryConfigurationResp:
    """Response body that describes an inventory configuration."""

    code: str
    """Unique code that identifies the inventory configuration."""
    created_at: str
    """Timestamp when the inventory configuration was created."""
    description: str
    """Human-readable description of the inventory configuration."""
    id_: str
    """Unique identifier for the inventory configuration."""
    initial_max_slots: int
    """Maximum number of slots available when an inventory of this configuration is first created."""
    max_instances_per_user: int
    """Maximum number of inventories of this configuration that a single user can own."""
    max_upgrade_slots: int
    """Maximum number of additional slots that inventories of this configuration can gain through upgrades."""
    name: str
    """Human-readable name of the inventory configuration."""
    namespace: str
    """Namespace that owns the inventory configuration."""
    status: str
    """Current status of the inventory configuration."""
    updated_at: str
    """Timestamp when the inventory configuration was last updated."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsInventoryConfigurationResp":
        return cls(
            code=d.get("code"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            id_=d.get("id"),
            initial_max_slots=d.get("initialMaxSlots"),
            max_instances_per_user=d.get("maxInstancesPerUser"),
            max_upgrade_slots=d.get("maxUpgradeSlots"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.initial_max_slots is not None:
            out["initialMaxSlots"] = self.initial_max_slots
        if self.max_instances_per_user is not None:
            out["maxInstancesPerUser"] = self.max_instances_per_user
        if self.max_upgrade_slots is not None:
            out["maxUpgradeSlots"] = self.max_upgrade_slots
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
