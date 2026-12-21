# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TierInput:
    """A DTO object for tier input."""

    required_exp: int | None = None
    """Required exp for tier, it will automatically use season defaultRequiredExp if not set"""
    rewards: dict[str, str] | None = None
    """Rewards for this tier, keyed by pass code with a list of reward codes as the value."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TierInput":
        return cls(
            required_exp=d.get("requiredExp"),
            rewards=d.get("rewards"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.required_exp is not None:
            out["requiredExp"] = self.required_exp
        if self.rewards is not None:
            out["rewards"] = self.rewards
        return out
