# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCycleStateResponse:
    cost: int | None = None
    """Cost of recovering a MISSED cycle, in minor units of the recovery currency (0 is free)."""
    cycle: int
    """Cycle number in the loop, starting at 1."""
    cycle_start: str
    """Start of the cycle. Format: ISO 8601 (RFC 3339). It is the cycleStart of a recovery request."""
    state: str
    """State of the cycle. Valid values: UPCOMING, IN_PROGRESS, READY_TO_CLAIM, CLAIMED, MISSED, RECOVERING, EXPIRED."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCycleStateResponse":
        return cls(
            cost=d.get("cost"),
            cycle=d.get("cycle"),
            cycle_start=d.get("cycleStart"),
            state=d.get("state"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cost is not None:
            out["cost"] = self.cost
        if self.cycle is not None:
            out["cycle"] = self.cycle
        if self.cycle_start is not None:
            out["cycleStart"] = self.cycle_start
        if self.state is not None:
            out["state"] = self.state
        return out
