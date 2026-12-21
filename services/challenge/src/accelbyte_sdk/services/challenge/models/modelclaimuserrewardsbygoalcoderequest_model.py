# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelClaimUserRewardsByGoalCodeRequest:
    """Request to claim a user's rewards for a specific goal code within a challenge."""

    goal_code: str
    """Unique code identifying the goal whose rewards to claim."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelClaimUserRewardsByGoalCodeRequest":
        return cls(
            goal_code=d.get("goalCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.goal_code is not None:
            out["goalCode"] = self.goal_code
        return out
