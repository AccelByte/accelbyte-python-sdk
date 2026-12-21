# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserCycleRankingResponseDetail:
    """A user's ranking details for a specific ranking cycle."""

    additional_data: dict[str, Any] | None = None
    """Extra metadata associated with the ranking entry."""
    cycle_id: str
    """Unique identifier for the ranking cycle."""
    hidden: bool | None = None
    """Whether the leaderboard hides the user's ranking from public views."""
    point: float
    """The user's point total for this cycle."""
    rank: int
    """The user's position on the leaderboard for this cycle."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserCycleRankingResponseDetail":
        return cls(
            additional_data=d.get("additionalData"),
            cycle_id=d.get("cycleId"),
            hidden=d.get("hidden"),
            point=d.get("point"),
            rank=d.get("rank"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.cycle_id is not None:
            out["cycleId"] = self.cycle_id
        if self.hidden is not None:
            out["hidden"] = self.hidden
        if self.point is not None:
            out["point"] = self.point
        if self.rank is not None:
            out["rank"] = self.rank
        return out
