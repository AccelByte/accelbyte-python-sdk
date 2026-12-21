# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFailedClaimReward:
    id_: str
    """Unique identifier for the reward that was not granted."""
    reason: str
    """Stable reason code. Valid values: ITEM_NOT_FOUND, INVALID_ITEM, PLATFORM_ERROR, STATISTIC_ERROR, GRANT_IN_PROGRESS (another grant of this reward is running; retry later)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFailedClaimReward":
        return cls(
            id_=d.get("id"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.reason is not None:
            out["reason"] = self.reason
        return out
