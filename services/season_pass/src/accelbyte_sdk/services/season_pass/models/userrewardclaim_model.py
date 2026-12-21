# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserRewardClaim:
    """A DTO object for claiming user reward."""

    pass_code: str
    """Code of the pass that unlocks this reward."""
    reward_code: str
    """Code of the reward to claim."""
    tier_index: int
    """Zero-based index of the tier that unlocked this reward."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserRewardClaim":
        return cls(
            pass_code=d.get("passCode"),
            reward_code=d.get("rewardCode"),
            tier_index=d.get("tierIndex"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pass_code is not None:
            out["passCode"] = self.pass_code
        if self.reward_code is not None:
            out["rewardCode"] = self.reward_code
        if self.tier_index is not None:
            out["tierIndex"] = self.tier_index
        return out
