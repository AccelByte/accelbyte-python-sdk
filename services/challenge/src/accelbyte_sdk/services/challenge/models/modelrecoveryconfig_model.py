# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelcyclecost_model import ModelCycleCost


@dataclass(kw_only=True)
class ModelRecoveryConfig:
    currency_code: str | None = None
    """Currency of the costs. Required when a cost is above 0."""
    cycle_costs: list[ModelCycleCost] | None = None
    """Cost overrides of single cycles of the loop."""
    default_cost: int | None = None
    """Cost of every cycle without an override, in minor units (0 is free). Without it and without an override a cycle cannot be recovered."""
    enabled: bool
    """Turn on recovery of missed cycles."""
    free_per_month: int | None = None
    """Free recoveries a player can make per UTC month. Omit for unlimited."""
    look_back: int | None = None
    """How many cycles back a player can recover: 1 is the last cycle only, N the last N cycles. Omit for the whole current loop."""
    max_per_day: int | None = None
    """Recoveries a player can make per UTC day. Omit for unlimited."""
    paid_per_month: int | None = None
    """Paid recoveries a player can make per UTC month. Omit for unlimited."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRecoveryConfig":
        return cls(
            currency_code=d.get("currencyCode"),
            cycle_costs=[
                ModelCycleCost.from_dict(x) for x in d.get("cycleCosts") or []
            ],
            default_cost=d.get("defaultCost"),
            enabled=d.get("enabled"),
            free_per_month=d.get("freePerMonth"),
            look_back=d.get("lookBack"),
            max_per_day=d.get("maxPerDay"),
            paid_per_month=d.get("paidPerMonth"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.cycle_costs is not None:
            out["cycleCosts"] = [x.to_dict() for x in self.cycle_costs]
        if self.default_cost is not None:
            out["defaultCost"] = self.default_cost
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.free_per_month is not None:
            out["freePerMonth"] = self.free_per_month
        if self.look_back is not None:
            out["lookBack"] = self.look_back
        if self.max_per_day is not None:
            out["maxPerDay"] = self.max_per_day
        if self.paid_per_month is not None:
            out["paidPerMonth"] = self.paid_per_month
        return out
