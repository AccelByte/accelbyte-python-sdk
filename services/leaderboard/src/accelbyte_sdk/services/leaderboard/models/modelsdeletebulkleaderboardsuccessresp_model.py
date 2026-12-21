# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDeleteBulkLeaderboardSuccessResp:
    """Details of a leaderboard that was successfully deleted in a bulk delete operation."""

    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard the delete operation removed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeleteBulkLeaderboardSuccessResp":
        return cls(
            leaderboard_code=d.get("leaderboardCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        return out
