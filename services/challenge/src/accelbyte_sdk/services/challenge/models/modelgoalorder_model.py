# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelgoalresponse_model import ModelGoalResponse


@dataclass(kw_only=True)
class ModelGoalOrder:
    """Pairing of a goal with its display order within a schedule."""

    goal: ModelGoalResponse
    order: int
    """Display order position of the goal within the schedule."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGoalOrder":
        return cls(
            goal=ModelGoalResponse.from_dict(d["goal"]) if d.get("goal") else None,
            order=d.get("order"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.goal is not None:
            out["goal"] = self.goal.to_dict()
        if self.order is not None:
            out["order"] = self.order
        return out
