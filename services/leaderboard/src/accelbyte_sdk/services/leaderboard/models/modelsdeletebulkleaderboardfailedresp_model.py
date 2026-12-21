# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDeleteBulkLeaderboardFailedResp:
    """Entry for a leaderboard the bulk delete operation could not remove, with an error reason."""

    error: str
    """Error message explaining why the leaderboard deletion failed."""
    leaderboard_code: str
    """Human-readable unique code identifying the leaderboard the delete operation failed on."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeleteBulkLeaderboardFailedResp":
        return cls(
            error=d.get("error"),
            leaderboard_code=d.get("leaderboardCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error is not None:
            out["error"] = self.error
        if self.leaderboard_code is not None:
            out["leaderboardCode"] = self.leaderboard_code
        return out
