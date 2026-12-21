# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIReferencingFleet:
    """Fleet reference associated with an image."""

    environment: str
    """Environment where the fleet reference exists."""
    fleet_id: str
    """Unique identifier for the referencing fleet."""
    namespace: str
    """Namespace that owns the referencing fleet."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIReferencingFleet":
        return cls(
            environment=d.get("environment"),
            fleet_id=d.get("fleetId"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.environment is not None:
            out["environment"] = self.environment
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
