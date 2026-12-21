# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelClaimUserRewardsReq:
    """Request to claim specific rewards by their IDs for the current user."""

    reward_i_ds: list[str]
    """Max 100 items"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelClaimUserRewardsReq":
        return cls(
            reward_i_ds=d.get("rewardIDs", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reward_i_ds is not None:
            out["rewardIDs"] = self.reward_i_ds
        return out
