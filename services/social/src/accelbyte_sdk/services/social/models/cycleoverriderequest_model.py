# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CycleOverrideRequest:
    """Request body for overriding stat value bounds on a specific stat cycle."""

    cycle_id: str
    """Unique identifier of the stat cycle to apply the override to."""
    maximum: float | None = None
    """Upper bound for the stat value in this cycle."""
    minimum: float | None = None
    """Lower bound for the stat value in this cycle."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CycleOverrideRequest":
        return cls(
            cycle_id=d.get("cycleId"),
            maximum=d.get("maximum"),
            minimum=d.get("minimum"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cycle_id is not None:
            out["cycleId"] = self.cycle_id
        if self.maximum is not None:
            out["maximum"] = self.maximum
        if self.minimum is not None:
            out["minimum"] = self.minimum
        return out
