# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APICapacity:
    """Available capacity information for an instance type in a region."""

    region: str
    """Region where the instance type capacity is available."""
    vm_count: int
    """Number of virtual machines available for the instance type in the region."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APICapacity":
        return cls(
            region=d.get("region"),
            vm_count=d.get("vmCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.region is not None:
            out["region"] = self.region
        if self.vm_count is not None:
            out["vmCount"] = self.vm_count
        return out
