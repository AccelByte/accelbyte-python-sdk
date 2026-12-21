# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkCycleStatsAdd:
    """Request body for adding stats to a stat cycle in bulk."""

    stat_codes: list[str]
    """List of stat codes to add to the cycle."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkCycleStatsAdd":
        return cls(
            stat_codes=d.get("statCodes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.stat_codes is not None:
            out["statCodes"] = self.stat_codes
        return out
