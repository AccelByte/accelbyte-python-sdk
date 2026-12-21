# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetRegionalServerCounts:
    """Server and VM counts for a fleet in a specific region."""

    claimed_server_count: int
    """Number of claimed servers in the region."""
    ready_server_count: int
    """Number of ready servers in the region."""
    region: str
    """Region these counts apply to."""
    running_vm_count: int
    """Number of virtual machines currently running in the region."""
    target_ds_count: int
    """Target number of dedicated servers in the region."""
    target_vm_count: int
    """Target number of virtual machines in the region."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetRegionalServerCounts":
        return cls(
            claimed_server_count=d.get("claimedServerCount"),
            ready_server_count=d.get("readyServerCount"),
            region=d.get("region"),
            running_vm_count=d.get("runningVmCount"),
            target_ds_count=d.get("targetDsCount"),
            target_vm_count=d.get("targetVmCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.claimed_server_count is not None:
            out["claimedServerCount"] = self.claimed_server_count
        if self.ready_server_count is not None:
            out["readyServerCount"] = self.ready_server_count
        if self.region is not None:
            out["region"] = self.region
        if self.running_vm_count is not None:
            out["runningVmCount"] = self.running_vm_count
        if self.target_ds_count is not None:
            out["targetDsCount"] = self.target_ds_count
        if self.target_vm_count is not None:
            out["targetVmCount"] = self.target_vm_count
        return out
