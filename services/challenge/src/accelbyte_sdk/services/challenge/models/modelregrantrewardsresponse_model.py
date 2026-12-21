# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelfailedclaimreward_model import ModelFailedClaimReward
from .modeluserreward_model import ModelUserReward


@dataclass(kw_only=True)
class ModelRegrantRewardsResponse:
    failed: list[ModelFailedClaimReward]
    """Always empty on 200."""
    granted: list[ModelUserReward]
    """Rewards granted by this call."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRegrantRewardsResponse":
        return cls(
            failed=[ModelFailedClaimReward.from_dict(x) for x in d.get("failed") or []],
            granted=[ModelUserReward.from_dict(x) for x in d.get("granted") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed is not None:
            out["failed"] = [x.to_dict() for x in self.failed]
        if self.granted is not None:
            out["granted"] = [x.to_dict() for x in self.granted]
        return out
