# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeluserreward_model import ModelUserReward


@dataclass(kw_only=True)
class ModelRecoverCycleResponse:
    rewards: list[ModelUserReward]
    """Rewards of the recovered cycle that were granted at once."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelRecoverCycleResponse":
        return cls(
            rewards=[ModelUserReward.from_dict(x) for x in d.get("rewards") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.rewards is not None:
            out["rewards"] = [x.to_dict() for x in self.rewards]
        return out
