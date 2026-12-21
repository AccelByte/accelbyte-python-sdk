# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIAccountLimits:
    """Limits and quotas configured for an AMS account."""

    allowed_node_classes: list[str] | None = None
    """Node classes the account can use for fleets."""
    allowed_regions: list[str] | None = None
    """Regions the account can use for fleets and services."""
    fleet_count: int | None = None
    """Fleet limit for the account."""
    fleet_vm_count: int | None = None
    """Fleet virtual machine limit for the account."""
    image_storage_quota_bytes: int | None = None
    """Image storage quota for the account, in bytes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAccountLimits":
        return cls(
            allowed_node_classes=d.get("allowedNodeClasses", []),
            allowed_regions=d.get("allowedRegions", []),
            fleet_count=d.get("fleetCount"),
            fleet_vm_count=d.get("fleetVmCount"),
            image_storage_quota_bytes=d.get("imageStorageQuotaBytes"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_node_classes is not None:
            out["allowedNodeClasses"] = self.allowed_node_classes
        if self.allowed_regions is not None:
            out["allowedRegions"] = self.allowed_regions
        if self.fleet_count is not None:
            out["fleetCount"] = self.fleet_count
        if self.fleet_vm_count is not None:
            out["fleetVmCount"] = self.fleet_vm_count
        if self.image_storage_quota_bytes is not None:
            out["imageStorageQuotaBytes"] = self.image_storage_quota_bytes
        return out
