# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDeleteBulkLeaderboardsReq:
    """Request body for a bulk leaderboard delete operation."""

    leaderboard_codes: list[str]
    """Leaderboard codes identifying the leaderboards to delete."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeleteBulkLeaderboardsReq":
        return cls(
            leaderboard_codes=d.get("leaderboardCodes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leaderboard_codes is not None:
            out["leaderboardCodes"] = self.leaderboard_codes
        return out
