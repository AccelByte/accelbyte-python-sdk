# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIAMSRegionsResponse:
    """Available AMS regions returned by the service."""

    regions: list[str] | None = None
    """List of region identifiers available for AMS fleets and services."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIAMSRegionsResponse":
        return cls(
            regions=d.get("regions", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.regions is not None:
            out["regions"] = self.regions
        return out
