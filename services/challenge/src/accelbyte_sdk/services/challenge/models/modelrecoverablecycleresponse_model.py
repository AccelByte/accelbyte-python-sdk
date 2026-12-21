# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRecoverableCycleResponse:
    cost: int
    """Cost of recovering it, in minor units of the recovery currency (0 is free)."""
    cycle_start: str
    """Start of the missed cycle; the cycleStart of a recover request. Format: ISO 8601 (RFC 3339)."""
    state: str
    """Valid values: MISSED, RECOVERING."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRecoverableCycleResponse":
        return cls(
            cost=d.get("cost"),
            cycle_start=d.get("cycleStart"),
            state=d.get("state"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cost is not None:
            out["cost"] = self.cost
        if self.cycle_start is not None:
            out["cycleStart"] = self.cycle_start
        if self.state is not None:
            out["state"] = self.state
        return out
