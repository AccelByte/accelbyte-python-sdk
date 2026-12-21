# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelStreakState:
    last_step_cycle: str
    """Start of the cycle of the latest step, empty before the first. Format: RFC 3339, UTC."""
    run: int
    """Run of the player."""
    step: int
    """Steps done in the run (the streak)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelStreakState":
        return cls(
            last_step_cycle=d.get("lastStepCycle"),
            run=d.get("run"),
            step=d.get("step"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.last_step_cycle is not None:
            out["lastStepCycle"] = self.last_step_cycle
        if self.run is not None:
            out["run"] = self.run
        if self.step is not None:
            out["step"] = self.step
        return out
