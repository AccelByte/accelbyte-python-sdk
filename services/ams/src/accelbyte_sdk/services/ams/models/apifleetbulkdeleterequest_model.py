# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetBulkDeleteRequest:
    """Fleet IDs to delete in one bulk request."""

    fleet_ids: list[str]
    """Fleet identifiers to delete in the bulk request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetBulkDeleteRequest":
        return cls(
            fleet_ids=d.get("fleetIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.fleet_ids is not None:
            out["fleetIds"] = self.fleet_ids
        return out
