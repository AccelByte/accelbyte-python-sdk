# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCycleCost:
    cost: int
    """Cost in minor units, 0 is free."""
    cycle: int
    """Cycle number in the loop, starting at 1."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCycleCost":
        return cls(
            cost=d.get("cost"),
            cycle=d.get("cycle"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cost is not None:
            out["cost"] = self.cost
        if self.cycle is not None:
            out["cycle"] = self.cycle
        return out
