# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelResolveSkippedReward:
    id_: str
    """Unique identifier for the reward."""
    reason: str
    """Stable reason code: NOT_FOUND, NOT_GRANT_FAILED, ALREADY_VOIDED, GRANT_IN_PROGRESS."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelResolveSkippedReward":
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
