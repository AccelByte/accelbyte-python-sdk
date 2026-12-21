# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelRegrantRewardsReq:
    confirm_ambiguous: bool
    """Must be true to send a statistic grant of unknown outcome again; the update may then be applied twice."""
    reward_ids: list[str]
    """Rewards to grant again. Max 100 items."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRegrantRewardsReq":
        return cls(
            confirm_ambiguous=d.get("confirmAmbiguous"),
            reward_ids=d.get("rewardIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.confirm_ambiguous is not None:
            out["confirmAmbiguous"] = self.confirm_ambiguous
        if self.reward_ids is not None:
            out["rewardIds"] = self.reward_ids
        return out
