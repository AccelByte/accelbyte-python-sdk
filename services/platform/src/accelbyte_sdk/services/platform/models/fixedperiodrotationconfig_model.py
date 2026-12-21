# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FixedPeriodRotationConfig:
    """Configuration for a fixed-period item rotation, including duration, item count, and backfill behavior."""

    backfill_type: str | None = None
    """Backfill type: NONE/CUSTOM, default is NONE"""
    duration: int | None = None
    """Duration: rotation duration, unit is minutes, min duration is 1"""
    item_count: int | None = None
    """Returned item count, min is 1, default is 1"""
    rule: str | None = None
    """Item rotation rule: SEQUENCE/LOOP. default is SEQUENCE"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FixedPeriodRotationConfig":
        return cls(
            backfill_type=d.get("backfillType"),
            duration=d.get("duration"),
            item_count=d.get("itemCount"),
            rule=d.get("rule"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_type is not None:
            out["backfillType"] = self.backfill_type
        if self.duration is not None:
            out["duration"] = self.duration
        if self.item_count is not None:
            out["itemCount"] = self.item_count
        if self.rule is not None:
            out["rule"] = self.rule
        return out
