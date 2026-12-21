# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsArchiveLeaderboardReq:
    """Request body for archiving leaderboard ranking data."""

    leaderboard_codes: list[str]
    """Leaderboard codes identifying the leaderboards to archive."""
    limit: int
    """Number of ranking records to archive per leaderboard."""
    slug: str
    """Slug identifying the archive destination."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsArchiveLeaderboardReq":
        return cls(
            leaderboard_codes=d.get("leaderboardCodes", []),
            limit=d.get("limit"),
            slug=d.get("slug"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leaderboard_codes is not None:
            out["leaderboardCodes"] = self.leaderboard_codes
        if self.limit is not None:
            out["limit"] = self.limit
        if self.slug is not None:
            out["slug"] = self.slug
        return out
