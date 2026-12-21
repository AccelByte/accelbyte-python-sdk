# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Recurring:
    """Recurring subscription configuration for an item, including billing cycle and trial settings."""

    cycle: str
    """Recurring cycle"""
    fixed_free_days: int
    """Fixed free days, 0 means not set"""
    fixed_trial_cycles: int
    """Fixed trial cycles, 0 means not set"""
    grace_days: int
    """Recurring grace days, retry recurring charge within configured days if charge fail, default 7"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Recurring":
        return cls(
            cycle=d.get("cycle"),
            fixed_free_days=d.get("fixedFreeDays"),
            fixed_trial_cycles=d.get("fixedTrialCycles"),
            grace_days=d.get("graceDays"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cycle is not None:
            out["cycle"] = self.cycle
        if self.fixed_free_days is not None:
            out["fixedFreeDays"] = self.fixed_free_days
        if self.fixed_trial_cycles is not None:
            out["fixedTrialCycles"] = self.fixed_trial_cycles
        if self.grace_days is not None:
            out["graceDays"] = self.grace_days
        return out
