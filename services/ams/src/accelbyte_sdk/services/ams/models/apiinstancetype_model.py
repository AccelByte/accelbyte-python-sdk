# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apicapacity_model import APICapacity


@dataclass(kw_only=True)
class APIInstanceType:
    """Available compute instance type details."""

    capacity: list[APICapacity]
    """Capacity information for the instance type across regions."""
    description: str
    """Human-readable description of the instance type."""
    id_: str
    """Unique identifier for the instance type."""
    is_baremetal: bool
    """Whether the instance type is bare metal."""
    memory_gi_b: float
    """Memory available on the instance type in GiB."""
    min_speed: str
    """Lowest network or disk speed associated with the instance type."""
    name: str
    """Display name of the instance type."""
    owner_account_id: str
    """Unique identifier for the account that owns the instance type."""
    processor_architecture: str
    """Processor architecture supported by the instance type."""
    provider: str
    """Infrastructure provider that offers the instance type."""
    virtual_cpu: int
    """Number of virtual CPUs available on the instance type."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIInstanceType":
        return cls(
            capacity=[APICapacity.from_dict(x) for x in d.get("capacity") or []],
            description=d.get("description"),
            id_=d.get("id"),
            is_baremetal=d.get("isBaremetal"),
            memory_gi_b=d.get("memoryGiB"),
            min_speed=d.get("minSpeed"),
            name=d.get("name"),
            owner_account_id=d.get("ownerAccountId"),
            processor_architecture=d.get("processorArchitecture"),
            provider=d.get("provider"),
            virtual_cpu=d.get("virtualCpu"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.capacity is not None:
            out["capacity"] = [x.to_dict() for x in self.capacity]
        if self.description is not None:
            out["description"] = self.description
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_baremetal is not None:
            out["isBaremetal"] = self.is_baremetal
        if self.memory_gi_b is not None:
            out["memoryGiB"] = self.memory_gi_b
        if self.min_speed is not None:
            out["minSpeed"] = self.min_speed
        if self.name is not None:
            out["name"] = self.name
        if self.owner_account_id is not None:
            out["ownerAccountId"] = self.owner_account_id
        if self.processor_architecture is not None:
            out["processorArchitecture"] = self.processor_architecture
        if self.provider is not None:
            out["provider"] = self.provider
        if self.virtual_cpu is not None:
            out["virtualCpu"] = self.virtual_cpu
        return out
