# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apifleetregionalservercounts_model import APIFleetRegionalServerCounts


@dataclass(kw_only=True)
class APIFleetListItemResponse:
    """Fleet summary returned in fleet list responses."""

    active: bool
    """Whether the fleet is active."""
    counts: list[APIFleetRegionalServerCounts]
    """Regional server counts for the fleet."""
    fallback_fleet: str
    """Name of the fallback fleet used when this fleet is unavailable."""
    id_: str
    """Unique identifier for the fleet."""
    image: str
    """Image name associated with the fleet."""
    instance_provider: str
    """Infrastructure provider used by the fleet."""
    is_local: bool
    """Whether the fleet is a local fleet."""
    name: str
    """Name of the fleet."""
    on_demand: bool
    """Whether the fleet uses on-demand capacity."""
    primary_fleet: str
    """Name of the primary fleet associated with this fleet."""
    regions: list[str]
    """Regions where the fleet is available."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetListItemResponse":
        return cls(
            active=d.get("active"),
            counts=[
                APIFleetRegionalServerCounts.from_dict(x) for x in d.get("counts") or []
            ],
            fallback_fleet=d.get("fallbackFleet"),
            id_=d.get("id"),
            image=d.get("image"),
            instance_provider=d.get("instanceProvider"),
            is_local=d.get("isLocal"),
            name=d.get("name"),
            on_demand=d.get("onDemand"),
            primary_fleet=d.get("primaryFleet"),
            regions=d.get("regions", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.counts is not None:
            out["counts"] = [x.to_dict() for x in self.counts]
        if self.fallback_fleet is not None:
            out["fallbackFleet"] = self.fallback_fleet
        if self.id_ is not None:
            out["id"] = self.id_
        if self.image is not None:
            out["image"] = self.image
        if self.instance_provider is not None:
            out["instanceProvider"] = self.instance_provider
        if self.is_local is not None:
            out["isLocal"] = self.is_local
        if self.name is not None:
            out["name"] = self.name
        if self.on_demand is not None:
            out["onDemand"] = self.on_demand
        if self.primary_fleet is not None:
            out["primaryFleet"] = self.primary_fleet
        if self.regions is not None:
            out["regions"] = self.regions
        return out
